"""
Demo Mode Database - No MongoDB Required
Uses in-memory dictionaries for testing
"""

class DemoDatabase:
    # In-memory storage
    admins = []
    students = []
    embeddings = []
    exams = []
    questions = []
    results = []
    
    @staticmethod
    def initialize():
        print("✅ Demo Mode: Using in-memory database (no MongoDB required)")
        
        # Add default admin
        import bcrypt
        hashed_pw = bcrypt.hashpw(b'admin123', bcrypt.gensalt())
        DemoDatabase.admins.append({
            "admin_id": "ADMIN001",
            "username": "admin",
            "password": hashed_pw,
            "email": "admin@demo.com"
        })
        print("✅ Default admin created (username: admin, password: admin123)")

class DemoCollection:
    def __init__(self, data_list):
        self.data = data_list
    
    def find_one(self, query, projection=None):
        for item in self.data:
            match = all(item.get(k) == v for k, v in query.items())
            if match:
                if projection and "_id" in projection and projection["_id"] == 0:
                    return {k: v for k, v in item.items() if k != "_id"}
                return item
        return None
    
    def find(self, query=None, projection=None):
        query = query or {}
        results = []
        for item in self.data:
            if not query:
                results.append(item)
            else:
                match = all(item.get(k) == v for k, v in query.items())
                if match:
                    if projection and "_id" in projection and projection["_id"] == 0:
                        results.append({k: v for k, v in item.items() if k != "_id"})
                    else:
                        results.append(item)
        return DemoCursor(results)
    
    def insert_one(self, document):
        self.data.append(document)
        return type('obj', (object,), {'inserted_id': len(self.data)})()
    
    def update_one(self, query, update):
        for item in self.data:
            match = all(item.get(k) == v for k, v in query.items())
            if match:
                if "$set" in update:
                    item.update(update["$set"])
                return
    
    def delete_one(self, query):
        for i, item in enumerate(self.data):
            match = all(item.get(k) == v for k, v in query.items())
            if match:
                self.data.pop(i)
                return

class DemoCursor:
    def __init__(self, data):
        self.data = data
        self.index = 0
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.index < len(self.data):
            result = self.data[self.index]
            self.index += 1
            return result
        raise StopIteration
    
    def sort(self, key, direction=-1):
        # Simple sort implementation
        return self
    
    def limit(self, n):
        self.data = self.data[:n]
        return self

# Helper functions
def get_admins(): 
    return DemoCollection(DemoDatabase.admins)

def get_students(): 
    return DemoCollection(DemoDatabase.students)

def get_embeddings(): 
    return DemoCollection(DemoDatabase.embeddings)

def get_exams(): 
    return DemoCollection(DemoDatabase.exams)

def get_questions(): 
    return DemoCollection(DemoDatabase.questions)

def get_answers(): 
    return DemoCollection(DemoDatabase.results)

def get_results(): 
    return DemoCollection(DemoDatabase.results)
