import sys
import logging

def error_message_detail(error: Exception, error_detail:sys) -> str:
    """
    Extracts detailed information about an exception, including the filename, line number, and error message.
    :param error: The exception object.
    :param error_detail: The sys module to access exception information.
    :return: A string containing the detailed error information.
    """
    #extract traceback details(exception info)
    _, _, exc_tb = error_detail.exc_info()
    #get the filename where the exception occurred
    file_name = exc_tb.tb_frame.f_code.co_filename
    #get the line number where the exception occurred
    line_number = exc_tb.tb_lineno
    #get the error message
    error_message = f"Error occurred in {file_name} at line {line_number}:{str(error)}"

    #log the error message
    logging.error(error_message)

    return error_message

class MyException(Exception):
    """
    Custom exception class that extends the built-in Exception class.
    It provides additional context about the exception, including detailed error information.
    """
    def __init__(self, error: Exception, error_detail: sys):
        """
        Initializes the MyException instance with the provided error and error details.
        :param error: The exception object.
        :param error_detail: The sys module to access exception information.
        """
        #get the detailed error message using the error_message_detail function
        self.error_message = error_message_detail(error, error_detail)
        #call the superclass constructor with the detailed error message
        super().__init__(self.error_message)

    def __str__(self):
        """
        Returns a string representation of the MyException instance.
        :return: A string containing the detailed error message.
        """
        return self.error_message