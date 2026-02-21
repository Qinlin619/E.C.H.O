import asyncio
from websockets.server import serve

connected_clients = set()

async def handle_client(websocket, path):
    # Add client to the connected set
    connected_clients.add(websocket)
    print("P5 sketch connected.")
    try:
        async for message in websocket:
            # Handle client messages here if needed
            pass
    finally:
        # Remove client from the connected set when connection is closed
        print("P5 sketch disconnected.")
        connected_clients.remove(websocket)

async def broadcast(message):
    if connected_clients:
        # Broadcast message to all connected clients
        await asyncio.wait([asyncio.create_task(ws.send(message) for ws in connected_clients)])

# This function takes a story id and tels the websocket server to broadcast
def new_story(story_id: str):
    asyncio.run(broadcast_new_story(story_id))

# This Websocket server function will take a story Id and append it to a message.
# This message wil be send to all connected p5 instances
async def broadcast_new_story(story_id: str):
    # Call broadcast function to send the message to all clients
    await broadcast(f"New story [{story_id}]")

async def main():
    # Start WebSocket server
    async with serve(handle_client, "localhost", 8765):
        await asyncio.Future()  # Run forever

def start_connector():
    print("The p5 connector is running on port 8765.")
    asyncio.run(main())

