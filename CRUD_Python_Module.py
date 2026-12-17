"""Reusable CRUD operations for Grazioso Salvare's MongoDB animal records.

Save this module in the same folder as ProjectOneTestScript.ipynb.
"""

from pymongo import MongoClient
from pymongo.errors import PyMongoError


class AnimalShelter:
    """Connect to the animal collection and provide reusable CRUD methods."""

    def __init__(
        self,
        username,
        password,
        host="localhost",
        port=27017,
        database="aac",
        collection="animals",
        auth_source="admin",
    ):
        """Initialize a MongoDB client using supplied login credentials.

        The account 'aacuser' is registered in the 'admin' auth database
        and has readWrite permissions on the lowercase 'aac' database.
        """
        self.client = MongoClient(
            host=host,
            port=port,
            username=username,
            password=password,
            authSource=auth_source,
            serverSelectionTimeoutMS=5000,
        )
        self.database = self.client[database]
        self.collection = self.database[collection]

        # Fail immediately if MongoDB cannot be reached or login fails.
        try:
            self.client.admin.command("ping")
        except PyMongoError:
            self.client.close()
            raise

    def create(self, data):
        """Insert a document; return True on success, False otherwise."""
        if not isinstance(data, dict) or not data:
            return False
        try:
            return bool(self.collection.insert_one(data).acknowledged)
        except (PyMongoError, TypeError, ValueError) as error:
            print(f"Create failed: {error}")
            return False

    def read(self, query):
        """Return all matching documents as a list, or [] on failure."""
        if not isinstance(query, dict):
            return []
        try:
            # find() returns a cursor; materialize it for calling scripts.
            return list(self.collection.find(query))
        except (PyMongoError, TypeError, ValueError) as error:
            print(f"Read failed: {error}")
            return []

    def update(self, query, update_data):
        """Modify matching documents and return their modified count.

        Supply an update document such as {'$set': {'name': 'Buddy'}}.
        To avoid accidental bulk changes, an empty filter is rejected.
        """
        if (not isinstance(query, dict) or not query
                or not isinstance(update_data, dict) or not update_data):
            return 0
        try:
            result = self.collection.update_many(query, update_data)
            return result.modified_count
        except (PyMongoError, TypeError, ValueError) as error:
            print(f"Update failed: {error}")
            return 0

    def delete(self, query):
        """Remove matching documents and return their deleted count.

        An empty filter is rejected to protect existing shelter records.
        """
        if not isinstance(query, dict) or not query:
            return 0
        try:
            result = self.collection.delete_many(query)
            return result.deleted_count
        except (PyMongoError, TypeError, ValueError) as error:
            print(f"Delete failed: {error}")
            return 0

    def close(self):
        """Close the MongoDB client connection when finished."""
        self.client.close()
