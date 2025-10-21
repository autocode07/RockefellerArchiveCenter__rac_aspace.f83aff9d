import csv


class Serializer:

    def __init__(self, filename, filemode='w'):
        """Sets initial attributes for serializers.

        Ensures that a filemode is provided which supports write operations, and
        replaces the filename extension if it does not match the extension
        specified by the class.

        Args:
            filename (str): a filename at which the data should be serialized.
            filemode (str): Optional argument used when opening files.
        """
        # Ensure filemode supports write operations
        if 'w' not in filemode and 'a' not in filemode and '+' not in filemode:
            raise ValueError("filemode must support write operations")
        
        self.filemode = filemode
        
        # Replace filename extension if it doesn't match the class extension
        if hasattr(self, 'extension'):
            # Split filename and extension
            if '.' in filename:
                base_name = filename.rsplit('.', 1)[0]
            else:
                base_name = filename
            self.filename = f"{base_name}.{self.extension}"
        else:
            self.filename = filename

    def write_data(self, data):
        """Writes data to a file.

        Args:
            data (dict or list): a sequence of dicts.
        """
        # If data is a single dict, convert to list
        if isinstance(data, dict):
            data = [data]
        
        if not data:
            return
        
        # Get delimiter from class attribute, default to comma
        delimiter = getattr(self, 'delimiter', ',')
        
        # Get fieldnames from the first dictionary
        fieldnames = data[0].keys()
        
        with open(self.filename, self.filemode, newline='') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames, delimiter=delimiter)
            writer.writeheader()
            writer.writerows(data)


class CSVWriter(Serializer):
    """Writes data to a CSV file."""

    delimiter = ","
    extension = "csv"


class TSVWriter(Serializer):
    """Writes data to a TSV file."""

    delimiter = "\t"
    extension = "tsv"
