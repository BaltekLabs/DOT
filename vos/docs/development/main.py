import asyncio
import pygame
import sys
from typing import Optional

from core.event.event_bus import EventBus, Event, Priority
from ui.circle import Circle, CircleState, CircleConfig
from ui.text_input import TextInput

class VoiceOS:
    def __init__(self, width: int = 800, height: int = 600):
        pygame.init()
        pygame.display.set_caption("VoiceOS")
        
        self.width = width
        self.height = height
        self.screen = pygame.display.set_mode((width, height))
        self.clock = pygame.time.Clock()
        
        self.circle = Circle(self.screen, CircleConfig(
            radius=150,
            num_points=300,
            line_thickness=2
        ))
        
        self.event_bus = EventBus()
        self._setup_event_handlers()
        
        self.running = False
        self.event_queue = asyncio.Queue()
        self.text_input = TextInput(self.screen)
        
    def _setup_event_handlers(self):
        self.event_bus.subscribe("user_input", self._handle_user_input)
        self.event_bus.subscribe("text_input", self._handle_text_input)  # Add this line
        print("Subscribed to user_input and text_input events")
    
    async def _handle_text_input(self, event: Event):
        print(f"Processing text input: {event.data}")
        
        self.circle.set_state(CircleState.LISTENING)
        await asyncio.sleep(2.0)  # Longer delay to see the state
        
        self.circle.set_state(CircleState.PROCESSING)
        await asyncio.sleep(2.0)
        
        self.circle.set_state(CircleState.RESPONDING)
        await asyncio.sleep(2.0)
        
        self.circle.set_state(CircleState.IDLE)
        
        self.circle.set_state(CircleState.IDLE)
    
    async def _handle_user_input(self, event: Event):
        print("Starting state transitions")  # Debug print
        
        try:
            # First transition to LISTENING state briefly
            print("→ LISTENING")
            self.circle.set_state(CircleState.LISTENING)
            await asyncio.sleep(0.5)
            
            # Then to PROCESSING state
            print("→ PROCESSING")
            self.circle.set_state(CircleState.PROCESSING)
            await asyncio.sleep(1.0)
            
            # Finally back to IDLE
            print("→ IDLE")
            self.circle.set_state(CircleState.IDLE)
            
        except Exception as e:
            print(f"Error during state transition: {e}")
    
    async def _process_pygame_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.key == pygame.K_SPACE and not self.text_input.active:
                    # Only trigger space event if not typing
                    print("Space key pressed - emitting event")
                    try:
                        await self.event_bus.emit(Event(
                            type="user_input",
                            data="space_pressed",
                            priority=Priority.HIGH
                        ))
                        print("Event emitted successfully")
                    except Exception as e:
                        print(f"Error emitting event: {e}")
                
                # Handle text input
                completed_text = self.text_input.handle_event(event)
                if completed_text:
                    print(f"Text input completed: {completed_text}")
                    await self.event_bus.emit(Event(
                        type="text_input",
                        data=completed_text,
                        priority=Priority.HIGH
                    ))
    
    async def _update(self):
        """Update game state"""
        dt = self.clock.get_time() / 1000.0
        self.circle.update(dt)
        self.text_input.update(dt)
    
    async def _draw(self):
        """Draw the current frame"""
        self.screen.fill((0, 0, 0))
        self.circle.draw()
        self.text_input.draw()  # Draw text input after circle
        pygame.display.flip()
    
    async def run(self):
        self.running = True
        print("Starting event bus")
        await self.event_bus.start()
        
        try:
            while self.running:
                await self._process_pygame_events()
                await self._update()   # This was missing earlier
                await self._draw()
                await asyncio.sleep(0)  # Allow other tasks to run
                self.clock.tick(60)
        finally:
            print("Shutting down")
            await self.event_bus.stop()
            pygame.quit()
def main():
    app = VoiceOS()
    asyncio.run(app.run())

if __name__ == "__main__":
    main()