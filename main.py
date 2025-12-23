"""
Main entry point for Replit
Imports keep_alive and runs the spam bot
"""
from keep_alive import keep_alive
import spam_bot

# Start the keep-alive web server
keep_alive()

# Run the spam bot
if __name__ == '__main__':
    import asyncio
    asyncio.run(spam_bot.main())
