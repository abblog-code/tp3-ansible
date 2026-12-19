#!/usr/bin/env python3 
import json 
  
inventory = { 
    "_meta": {"hostvars": {}}, 
    "lab_routers": { 
        "hosts": ["R1"], 
        "vars": { 
            "ansible_host": "192.168.1.1", 
            "ansible_network_os": "ios" 
        } 
    } 
} 
print(json.dumps(inventory))
