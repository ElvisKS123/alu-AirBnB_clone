# AirBnB Clone - The Console

## Description of the Project
This is the first phase of the AirBnB clone project, focusing on building a command-line interface to manage AirBnB objects. The project implements a storage system that serializes/deserializes objects to/from JSON format.

## Command Interpreter

### How to Start
To start the console, run:

```bash
./console.py
```

### How to Use
Once the console is running, you can use these commands:
- `create <class>`: Create a new instance of a class
- `show <class> <id>`: Display an instance's details
- `destroy <class> <id>`: Delete an instance
- `all [<class>]`: List all instances (or all of a class)
- `update <class> <id> <attr> "<value>"`: Update an instance
- `quit` or `EOF`: Exit the console

### Examples
```
(hbnb) create User
1234-1234-1234
(hbnb) show User 1234-1234-1234
[User] (1234-1234-1234) {'id': '1234-1234-1234', 'created_at': '...'}
(hbnb) all
["[User] (1234-1234-1234) {'id': '1234-1234-1234', ...}"]
(hbnb) update User 1234-1234-1234 first_name "John"
(hbnb) quit
```

## Contributing

### AUTHORS
Elvis Shimwa
Angel Bwiza

### Development Workflow
1. Create a new branch for your feature/fix
2. Make your changes
3. Submit a pull request for review
4. After approval, merge into main branch