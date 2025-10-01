'''csv_reader.py
Reads in data from .csv files
Simon Lartey
CS 251: Data Analysis and Visualization
Lab 1a
'''


def read_csv(filepath):
    '''Reads and returns the data from a CSV file located at `filepath`.

    Parameters:
    -----------
    filepath: str. Path to the .csv file to be read in.

    Returns:
    -----------
    List of lists. The data loaded from the .csv file.

    ----------------------------------------------------------------------------
    Example:
    For a .csv file that looks like:

    a,b,c
    1,2,3

    The corresponding list of lists that this function should return looks like:
    [[a, b, c], [1, 2, 3]]
    ----------------------------------------------------------------------------

    TODO:
    Write code below that does what the docstring above states (i.e. read in the .csv file, organize the data as a
    list of lists, return the list of lists).

    NOTE:
    - You should only use standard Python to implement this method. Do not import other modules.
    - Remember that Python has a helpful `split` string method that splits up a string into a list based on a delimitter
    of your choice.
    - There is a helpful string method to remove new line characters.
    - If you are not using a `with` block, don't forget to close the file handle!
    '''
    # YOUR CODE HERE (you can delete the pass statement below)

    data = []
    with open(filepath, "r") as file:
        for line in file:
            data.append(line.strip().split(","))
    return data

    pass


def read_cat_csv(filepath):
    '''Reads in a CSV file containing categorical data located at `filepath`. Codes the imported categorical data using
    ints (0, 1, ...).

    Parameters:
    -----------
    filepath: str. Path to the .csv file to be read in.

    Returns:
    -----------
    List of lists. The data loaded from the .csv file. ONLY contains ints. The ints represent each variables categorical
        levels coded as ints rather than strings.
    Dictionary. The dictionary that contains the mappings between categorical variable names (keys) and the corresponding
        list of unique levels (represented as STRINGS) of each categorical variable (values).

    ----------------------------------------------------------------------------
    Example:
    For a .csv file that looks like:

    a,1,hi
    b,2,hi
    c,2,hi

    The corresponding list of lists that this function should return looks like:
    [[0, 0, 0], [1, 1, 0], [2, 1, 0]]
    and the dictionary should look like (key -> value)
    'var1' -> ['a', 'b', 'c']
    'var2' -> ['1', '2']
    'var3' -> ['hi']
    ----------------------------------------------------------------------------

    TODO:
    Write code below that achieves what the docstring above states.

    NOTE:
    - Assume that the 3 categorical variables in categorical.csv are called and hard-coded as 'name', 'year', 'hobby'.
    We are doing this because the CSV files in today's lab do not have header or types rows. Use these keys in your
    dictionary.
    - You should only use standard Python to implement this method. Do not import other modules.
    - Your code from `read_csv` above should be a helpful starting point.
    - Reviewing your code in dictionary_practice.py should also be helpful.
    '''
    
    # KEEP ME
    # Names of the variables in categorical.csv in the correct order
    var_names = ['name', 'year', 'hobby']

    # YOUR CODE HERE
    # Initialize level dictionary to empty lists...
    
    
    data = []
    with open(filepath, "r") as file:
        for line in file:
            # Remove the newline character and split the line by commas
            line_data = line.strip().split(",")
            data.append(line_data)

    # the categories to be encoded
            
    categories = ['name', 'year', 'hobby']
    
    # Initialize a dictionary to keep track of each category's unique values and corresponding integers
    category_mappings = {category: {} for category in categories}
    int_data = []  # This will store the transformed data

    # Process each row in the data list
    for row in data:
        int_row = []
        for i in range(len(row)):
            category = categories[i]
            value = row[i]
            # Check if the value has already been assigned an integer; if not, assign a new one
            if value not in category_mappings[category]:
                category_mappings[category][value] = len(category_mappings[category])
            # Append the integer code for this value to the row
            int_row.append(category_mappings[category][value])
        # Append the encoded row to the list of transformed data
        int_data.append(int_row)

    # Convert the category mappings to a more readable format by listing only the unique values
    readable_mappings = {category: list(category_mappings[category].keys()) for category in categories}

    return int_data, readable_mappings
