from math import floor, ceil

import sys
import os
# Adding the parent directory to the system path
# '..' represents the directory above the current file
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Now we can import our config file
try:
    import futils as u
    print("[INFO][Fam's] Successfully imported utils.")
except ImportError as e:
    print(f"[WARNING] Import failed: {e}")

# Binary
class UniversalBinary:
    def __init__(self):
        pass

    @classmethod
    def INPUT_TYPES(cls):
        """
        Defines the inputs your node expects. 
        'required' inputs must be connected. 'optional' can be left blank.
        """
        return {
            "required": {
                "operation" : (["Add", "Subtract", "Multiply", "Divide", "Power (NOT IMPLEMETED)", "Root (NOT IMPLEMENTED)"], ),
                "a_selector" : (["Float", "Integer"], ),
                "b_selector" : (["Float", "Integer"], ),
                "a_float": ("FLOAT", {
                    "default": 0.0, 
                    }),
                "b_float": ("FLOAT", {
                    "default": 0.0, 
                    }),
                "a_int": ("INT", {
                    "default": 0, 
                    }),
                "b_int": ("INT", {
                    "default": 0, 
                    }),
                "int_rounding" : (["Round", "Floor", "Ceiling"], ),
            },
        }

    # The data types returned by the node (must match the execution method's return tuple)
    RETURN_TYPES = ("FLOAT", "INT")
    
    # The names of the output slots on the UI
    RETURN_NAMES = ("RESULT_FLOAT", "RESULT_INT")

    # The name of the Python method that handles the actual logic
    FUNCTION = "calculate"

    # Where this node lives in the right-click menu hierarchy
    CATEGORY = "Fams/Math"

    def calculate(self, operation, a_selector, b_selector, a_float, b_float, a_int, b_int, rounding):
        a     = 0
        b     = 0
        r     = 0
        r_int = 0


        if a_selector == "Float":
            a = a_float
        else:
            a = a_int

        if b_selector == "Float":
            b = b_float
        else:
            b = b_int
        

        if operation == "Add":
            r = a + b
        elif operation == "Subtract":
            r = a - b
        elif operation == "Multiply":
            r = a * b
        elif operation == "Divide":
            r = a / b


        if rounding == "Round":
            r_int = round(r)
        elif rounding == "Floor":
            r_int = floor(r)
        else:
            r_int = ceil(r)


        return (r, r_int)