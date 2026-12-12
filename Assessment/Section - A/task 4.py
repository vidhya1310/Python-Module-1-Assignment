# Custom exception class
class DiskWriteError(Exception):
    pass


def write_order_log(order_details):

    file = None

    try:
        # Open file in append mode
        file = open("orders_log.txt", "a")

        # Write order details
        file.write(order_details + "\n")

        # Ensure data is sent to the operating system
        file.flush()

        print("Order details saved successfully.")

    except OSError as e:

        # Raise custom exception with original error
        raise DiskWriteError(
            "Unable to write order details"
        ) from e

    finally:

        # Close file if it was opened
        if file is not None:
            file.close()

        print("File cleanup completed.")


# Calling the function
try:
    write_order_log("Order ID: 101, Amount: Rs 500")

except DiskWriteError as e:
    print("Error:", e)
    print("Original Error:", e.__cause__)