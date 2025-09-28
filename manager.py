# manager.py
import json 
import re

class ConversationManager:
    def __init__(self):
        self.conversations = {}
        self.conversation_states = {}

    def initialize_conversation(self, call_sid):

        pet_owner_info = {
            "guardian_name": "Max",
            "pet_name": "Buddy",
            "pet_species": "Dog",
            "pet_breed": "Golden Retriever",
            "pet_dob": "January 15, 2022",
            "preferred_appointment_date": "next Tuesday",
            "preferred_appointment_time": "3 PM",
            "appointment_confirmed": False
        }

        self.conversations[call_sid] = []
        self.conversation_states[call_sid] = {
            "pet_owner_info": pet_owner_info, 
        }

    def update_conversation(self, call_sid, role, content):
        if call_sid not in self.conversations:
            self.initialize_conversation(call_sid)
        
        self.conversations[call_sid].append({"role": role, "content": content})
        
        if role == "agent" and "appointment confirmed" in content.lower():
            state = self.get_conversation_state(call_sid)
            if state:
                state["pet_owner_info"]["appointment_confirmed"] = True
                self.conversation_states[call_sid] = state

    def get_conversation_context(self, call_sid):
        if call_sid not in self.conversations:
            self.initialize_conversation(call_sid)
        context_str = ""
        for msg in self.conversations[call_sid]:
            prefix = "Agent" if msg["role"] == "agent" else "Customer"
            context_str += f"{prefix}: {msg['content']}\n"
        return context_str.strip()

    def get_conversation_state(self, call_sid):
        return self.conversation_states.get(call_sid, {})
    
    def should_conclude(self, call_sid):
        state = self.get_conversation_state(call_sid)
        if not state:
            return False
        
        if state["pet_owner_info"]["appointment_confirmed"]:
            last_agent_message = ""
            if call_sid in self.conversations and self.conversations[call_sid]:
                agent_messages = [msg["content"] for msg in self.conversations[call_sid] if msg["role"] == "agent"]
                if agent_messages:
                    last_agent_message = agent_messages[-1].lower()
            
            goodbye_keywords = ["thank you", "goodbye", "have a great day", "all set"]
            if any(keyword in last_agent_message for keyword in goodbye_keywords):
                return True
                
        return False

conversation_manager = ConversationManager()