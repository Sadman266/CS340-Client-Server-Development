# Example Python Code to Insert a Document

from pymongo import MongoClient
from bson.objectid import ObjectId
from pymongo.errors import PyMongoError

class AnimalShelter(object):
    """ CRUD operations for Animal collection in MongoDB """

    def __init__(self, username, password):
        # Initializing the MongoClient. This helps to access the MongoDB
        # databases and collections. This is hard-wired to use the aac
        # database, the animals collection, and the aac user.
        #
        # You must edit the password below for your environment.
        #
        # Connection Variables
        #
        USER = username
        PASS = password
        HOST = 'localhost'
        PORT = 27017
        DB = 'aac'
        COL = 'animals'
        #
        # Initialize Connection
        #
        self.client = MongoClient(
            'mongodb://%s:%s@%s:%d/?authSource=admin' %
            (USER, PASS, HOST, PORT)
        )
        self.database = self.client['%s' % (DB)]
        self.collection = self.database['%s' % (COL)]

    # Create a method to return the next available record number for use in the create method

    # Complete this create method to implement the C in CRUD.
    def create(self, data):
        if data is not None:
            try:
                self.database.animals.insert_one(data)  # data should be dictionary
                return True
            except PyMongoError as error:
                print("An error occurred while inserting the document:", error)
                return False
        else:
            return False

    # Create method to implement the R in CRUD.
    def read(self, query):
        if query is not None:
            try:
                data = self.database.animals.find(query)
                return list(data)
            except PyMongoError as error:
                print("An error occurred while reading the documents:", error)
                return []
        else:
            return []
        
    # Create method to implement the U in CRUD.
    def update(self, query, new_values):
        if not isinstance(query, dict):
            return 0

        if not isinstance(new_values, dict) or not new_values:
            return 0

        try:
            # Update every document that matches the query
            result = self.collection.update_many(
                query,
                {"$set": new_values}
            )

            # Return the number of documents that were changed
            return result.modified_count

        except PyMongoError as error:
            print("An error occurred while updating the documents:", error)
            return 0
        
    # Create method to implement the D in CRUD.
    def delete(self, query):
        if not isinstance(query, dict):
            return 0

        try:
            # Delete every document that matches the query
            result = self.collection.delete_many(query)

            # Return the number of documents removed
            return result.deleted_count

        except PyMongoError as error:
            print("An error occurred while deleting the documents:", error)
            return 0