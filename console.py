#!/usr/bin/python3
"""
This module defines the entry point of the command interpreter.
"""
import cmd
import json
from models import storage
from models.base_model import BaseModel
from models.user import User


class HBNBCommand(cmd.Cmd):
    """
    Command interpreter for the AirBnB clone.
    """
    prompt = "(hbnb) "
    __classes = {
        "BaseModel",
        "User",
        "State",
        "City",
        "Amenity",
        "Place",
        "Review"
    }

    def emptyline(self):
        """Do nothing on empty line."""
        pass

    def do_quit(self, arg):
        """Quit command to exit the program."""
        return True

    def do_EOF(self, arg):
        """Exit the program on EOF (Ctrl+D)."""
        print()
        return True

    def do_create(self, arg):
        """Creates a new instance of BaseModel, saves it and prints the id.
        Usage: create <class name>
        """
        if not arg:
            print("** class name missing **")
            return
        
        if arg not in HBNBCommand.__classes:
            print("** class doesn't exist **")
            return
        
        new_instance = eval(arg)()
        new_instance.save()
        print(new_instance.id)

    def do_show(self, arg):
        """Prints the string representation of an instance.
        Usage: show <class name> <id>
        """
        args = arg.split()
        if not args:
            print("** class name missing **")
            return
        
        if args[0] not in HBNBCommand.__classes:
            print("** class doesn't exist **")
            return
        
        if len(args) < 2:
            print("** instance id missing **")
            return
        
        key = "{}.{}".format(args[0], args[1])
        objects = storage.all()
        
        if key in objects:
            print(objects[key])
        else:
            print("** no instance found **")

    def do_destroy(self, arg):
        """Deletes an instance based on the class name and id.
        Usage: destroy <class name> <id>
        """
        args = arg.split()
        if not args:
            print("** class name missing **")
            return
        
        if args[0] not in HBNBCommand.__classes:
            print("** class doesn't exist **")
            return
        
        if len(args) < 2:
            print("** instance id missing **")
            return
        
        key = "{}.{}".format(args[0], args[1])
        objects = storage.all()
        
        if key in objects:
            del objects[key]
            storage.save()
        else:
            print("** no instance found **")

    def do_all(self, arg):
        """Prints all string representation of all instances.
        Usage: all [<class name>]
        """
        objects = storage.all()
        result = []
        
        if not arg:
            for obj in objects.values():
                result.append(str(obj))
        else:
            if arg not in HBNBCommand.__classes:
                print("** class doesn't exist **")
                return
            for key, obj in objects.items():
                if key.split('.')[0] == arg:
                    result.append(str(obj))
        
        print(result)

    def do_update(self, arg):
        """Updates an instance based on the class name and id.
        Usage: update <class name> <id> <attribute name> "<attribute value>"
        """
        args = arg.split()
        if not args:
            print("** class name missing **")
            return
        
        if args[0] not in HBNBCommand.__classes:
            print("** class doesn't exist **")
            return
        
        if len(args) < 2:
            print("** instance id missing **")
            return
        
        key = "{}.{}".format(args[0], args[1])
        objects = storage.all()
        
        if key not in objects:
            print("** no instance found **")
            return
        
        if len(args) < 3:
            print("** attribute name missing **")
            return
        
        if len(args) < 4:
            print("** value missing **")
            return
        
        obj = objects[key]
        attr_name = args[2]
        attr_value = args[3].strip('"')
        
        # Convert attribute value to the correct type
        if hasattr(obj, attr_name):
            attr_type = type(getattr(obj, attr_name))
            try:
                if attr_type in (int, float, str):
                    attr_value = attr_type(attr_value)
            except ValueError:
                pass
        
        setattr(obj, attr_name, attr_value)
        obj.save()


if __name__ == '__main__':
    HBNBCommand().cmdloop()
