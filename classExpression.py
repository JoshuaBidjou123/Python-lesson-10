class Expression:
      
    # Initializing (Constructor)
    def __init__(self):
        print('num1 created.')

    # Deleting (Destructor)
    def __del__(self):
      print('Destructor called, num2 deleted.')

obj = ()
del obj