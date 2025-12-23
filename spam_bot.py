import os
import time
import asyncio
import random
from datetime import datetime, timedelta
from telethon import TelegramClient, events
from telethon.tl.types import Channel, Chat
from telethon.errors import FloodWaitError, ChatWriteForbiddenError, InterdcCallRichErrorError
from telethon.tl.functions.messages import GetDialogFiltersRequest
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configuration
# Account 1
API_ID = int(os.getenv('API_ID'))
API_HASH = os.getenv('API_HASH')
PHONE_NUMBER = os.getenv('PHONE_NUMBER')

# Account 2 (Optional)
PHONE_NUMBER_2 = os.getenv('PHONE_NUMBER_2')
API_ID_2 = os.getenv('API_ID_2')
API_HASH_2 = os.getenv('API_HASH_2')

# If API 2 details are missing but phone 2 exists, use API 1 details
if PHONE_NUMBER_2 and not API_ID_2:
    API_ID_2 = API_ID
    API_HASH_2 = API_HASH
elif API_ID_2:
    API_ID_2 = int(API_ID_2)

INTERVAL_MINUTES = int(os.getenv('INTERVAL_MINUTES', 30))

# Load message from file
MESSAGE_FILE = 'message.txt'
try:
    with open(MESSAGE_FILE, 'r', encoding='utf-8') as f:
        MESSAGE = f.read()
except FileNotFoundError:
    print(f"❌ Error: {MESSAGE_FILE} not found!")
    MESSAGE = None

# Folder names to target
TARGET_FOLDERS = ['SPAM', 'SPAM1']
SESSION_BASE_NAME = 'lokketo_spam_bot'

class SpamBot:
    def __init__(self):
        self.clients = [] # List of (client, phone_number) tuples
        self.current_client_index = 0 # Track which account's turn it is
        self.target_groups_by_folder = {}  # Organize by folder name
        self.cycle_count = 0
        self.is_running = False
        self.should_stop = False
        self.last_run_time = None
        self.next_run_time = None
        self.total_success = 0
        self.total_fail = 0
        self.status = "STOPPED"
        self.logs = []

    def log(self, message):
        """Add message to internal logs and print"""
        timestamp = datetime.now().strftime("[%H:%M:%S]")
        log_entry = f"{timestamp} {message}"
        print(log_entry)
        self.logs.append(log_entry)
        # Keep only last 100 logs
        if len(self.logs) > 100:
            self.logs.pop(0)
        
    async def start(self):
        """Start the bot"""
        self.log("🚀 Starting Lokketo Spam Bot (Multi-Account Alternating)...")
        
        # Prepare accounts
        accounts = []
        if PHONE_NUMBER:
            accounts.append({'phone': PHONE_NUMBER, 'api_id': API_ID, 'api_hash': API_HASH, 'id': 1})
        
        if PHONE_NUMBER_2:
            accounts.append({'phone': PHONE_NUMBER_2, 'api_id': API_ID_2, 'api_hash': API_HASH_2, 'id': 2})
            
        if not accounts:
            self.log("❌ No accounts configured in .env!")
            return

        self.clients = []
        
        try:
            for acc in accounts:
                session_name = f"{SESSION_BASE_NAME}_{acc['id']}"
                self.log(f"📱 Connecting Account {acc['id']} ({acc['phone']})...")
                
                client = TelegramClient(session_name, acc['api_id'], acc['api_hash'])
                await client.start(phone=acc['phone'])
                
                me = await client.get_me()
                self.log(f"✅ Account {acc['id']} connected as {me.first_name} (@{me.username})")
                
                self.clients.append({
                    'client': client,
                    'phone': acc['phone'],
                    'id': acc['id'],
                    'me': me
                })
            
            # Get target groups for all clients
            await self.get_target_groups()
            
            total_groups = sum(len(groups) for groups in self.target_groups_by_folder.values())
            
            if total_groups == 0:
                self.log("❌ No groups found in target folders for any account!")
                self.log(f"   Make sure you have groups in folders: {', '.join(TARGET_FOLDERS)}")
                return
            
            self.log(f"✅ Found {total_groups} groups total to spam")
            for folder_name, groups in self.target_groups_by_folder.items():
                self.log(f"   📁 {folder_name}: {len(groups)} groups")
            self.log(f"⏰ Will send messages every {INTERVAL_MINUTES} minutes, alternating accounts")
            
            self.is_running = True
            self.status = "RUNNING"
            await self.spam_loop()
            
        except Exception as e:
            self.log(f"❌ Fatal error: {e}")
            import traceback
            traceback.print_exc()
            self.status = "ERROR"
            self.is_running = False

    async def get_target_groups(self):
        """Get all groups from target folders for all accounts"""
        self.log(f"🔍 Searching for groups in folders: {', '.join(TARGET_FOLDERS)}")
        
        # Reset targets
        self.target_groups_by_folder = {}
        
        for client_info in self.clients:
            client = client_info['client']
            acc_id = client_info['id']
            
            # Get all folder definitions and their included chats
            folders_data = {}  # folder_name -> set of chat_ids
            
            try:
                result = await client(GetDialogFiltersRequest())
                
                if hasattr(result, 'filters'):
                    # self.log(f"   [Acc {acc_id}] Available folders: {', '.join([f.title for f in result.filters if hasattr(f, 'title')])}")
                    
                    for folder in result.filters:
                        if hasattr(folder, 'title'):
                            # Case-insensitive check
                            if folder.title.lower() in [t.lower() for t in TARGET_FOLDERS]:
                                self.log(f"   [Acc {acc_id}] 📁 Found target folder: '{folder.title}'")
                                
                                chat_ids = set()
                                # Get all included chats/peers from this folder
                                if hasattr(folder, 'include_peers'):
                                    for peer in folder.include_peers:
                                        # Extract the chat/channel ID from the peer
                                        if hasattr(peer, 'channel_id'):
                                            chat_ids.add(peer.channel_id)
                                        elif hasattr(peer, 'chat_id'):
                                            chat_ids.add(peer.chat_id)
                                        elif hasattr(peer, 'user_id'):
                                            pass
                                
                                # Use original title for key to match display
                                folders_data[folder.title] = chat_ids
                                # self.log(f"   [Acc {acc_id}] ✓ Found {len(chat_ids)} chats in '{folder.title}'")
                
            except Exception as e:
                self.log(f"   ❌ [Acc {acc_id}] Error getting folders: {e}")
                continue
            
            # Now get the actual entities for these chat IDs
            if folders_data:
                self.log(f"   [Acc {acc_id}] 🔎 Fetching chat details...")
                
                async for dialog in client.iter_dialogs():
                    dialog_id = None
                    if isinstance(dialog.entity, Channel):
                        dialog_id = dialog.entity.id
                    elif isinstance(dialog.entity, Chat):
                        dialog_id = dialog.entity.id
                    
                    for folder_name, chat_ids in folders_data.items():
                        if dialog_id and dialog_id in chat_ids:
                            if folder_name not in self.target_groups_by_folder:
                                self.target_groups_by_folder[folder_name] = []
                                
                            self.target_groups_by_folder[folder_name].append({
                                'id': dialog.id,
                                'title': dialog.title,
                                'entity': dialog.entity,
                                'client': client, # Store which client to use
                                'acc_id': acc_id
                            })

        self.log(f"   ✅ Ready to spam!")
    
    async def send_message_to_group(self, group):
        """Send message to a single group with error handling"""
        client = group['client']
        acc_id = group['acc_id']
        
        try:
            if not MESSAGE:
                self.log("❌ Message is empty!")
                return False
                
            await client.send_message(group['entity'], MESSAGE)
            return True
            
        except FloodWaitError as e:
            if e.seconds > 60:
                self.log(f"   ⚠️ [Acc {acc_id}] FloodWait too long ({e.seconds}s). Skipping group to avoid blocking.")
                return False
            
            self.log(f"   ⚠️ [Acc {acc_id}] FloodWait: Waiting {e.seconds} seconds...")
            await asyncio.sleep(e.seconds)
            # Retry once
            try:
                await client.send_message(group['entity'], MESSAGE)
                return True
            except Exception as retry_e:
                self.log(f"   ❌ [Acc {acc_id}] Retry failed: {retry_e}")
                return False
        except ChatWriteForbiddenError:
            self.log(f"   ❌ [Acc {acc_id}] No permission to write in {group['title']}")
            return False
        except InterdcCallRichErrorError as e:
            self.log(f"   ❌ [Acc {acc_id}] Telegram Internal Error (InterdcCallRichErrorError): {e}")
            return False
        except Exception as e:
            self.log(f"   ❌ [Acc {acc_id}] Error in {group['title']}: {str(e)}")
            return False
    
    async def spam_cycle(self):
        """Execute one spam cycle for the current account"""
        self.cycle_count += 1
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.last_run_time = timestamp
        
        current_client_info = self.clients[self.current_client_index]
        current_acc_id = current_client_info['id']
        
        self.log(f"🔄 CYCLE #{self.cycle_count} STARTED - Using Account {current_acc_id}")
        
        cycle_success = 0
        cycle_fail = 0
        
        # Process each folder one by one
        for folder_name in TARGET_FOLDERS:
            if self.should_stop:
                break
                
            if folder_name not in self.target_groups_by_folder:
                continue
                
            groups = self.target_groups_by_folder[folder_name]
            
            # Filter groups for current account
            my_groups = [g for g in groups if g['acc_id'] == current_acc_id]
            
            if not my_groups:
                continue
                
            self.log(f"📁 Processing folder: {folder_name} ({len(my_groups)} groups for Acc {current_acc_id})")
            
            for i, group in enumerate(my_groups, 1):
                if self.should_stop:
                    break
                    
                # self.log(f"[{i}/{len(my_groups)}] [Acc {group['acc_id']}] Sending to: {group['title']}")
                
                success = await self.send_message_to_group(group)
                
                if success:
                    cycle_success += 1
                    self.total_success += 1
                else:
                    cycle_fail += 1
                    self.total_fail += 1
            
            if self.should_stop:
                break
                
            self.log(f"✅ Folder '{folder_name}' completed for Acc {current_acc_id}")
        
        self.log(f"📊 CYCLE #{self.cycle_count} COMPLETED - Success: {cycle_success}, Failed: {cycle_fail}")
    
    async def spam_loop(self):
        """Main loop for scheduling spam"""
        while self.is_running and not self.should_stop:
            await self.spam_cycle()
            
            if self.should_stop:
                break
            
            # Switch to next account for next run
            self.current_client_index = (self.current_client_index + 1) % len(self.clients)
            
            # Calculate next run time
            next_run = datetime.now() + timedelta(minutes=INTERVAL_MINUTES)
            self.next_run_time = next_run.strftime("%H:%M:%S")
            
            next_acc_id = self.clients[self.current_client_index]['id']
            self.log(f"⏳ Waiting {INTERVAL_MINUTES} minutes until {self.next_run_time} (Next: Account {next_acc_id})...")
            self.status = "WAITING"
            
            # Wait in smaller chunks to allow stopping
            wait_seconds = INTERVAL_MINUTES * 60
            for _ in range(wait_seconds):
                if self.should_stop:
                    break
                await asyncio.sleep(1)
            
            self.status = "RUNNING"
            
        self.is_running = False
        self.status = "STOPPED"
        self.should_stop = False
        self.log("🛑 Bot stopped.")

    def stop(self):
        """Signal the bot to stop"""
        self.should_stop = True
        self.log("🛑 Stopping bot...")

# Global instance for web server
bot_instance = SpamBot()

async def main():
    await bot_instance.start()

if __name__ == '__main__':
    import asyncio
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n🛑 Bot stopped by user")
