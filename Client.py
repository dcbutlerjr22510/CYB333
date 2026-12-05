python
import socket

# Server connection details (must match server.py)
HOST = "127.0.0.1"
PORT = 65432
BUFFER_SIZE = 1024
TIMEOUT = 5.0  # Connection timeout in seconds


def start_client() -> None:
    """Connect to the TCP server and exchange messages."""
    # Create an IPv4 TCP socket with automatic resource cleanup
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        client_socket.settimeout(TIMEOUT)

        try:
            print(f"[CONNECTING] Attempting to connect to {HOST}:{PORT}...")
            client_socket.connect((HOST, PORT))
            print(f"[CONNECTED] Successfully connected to {HOST}:{PORT}")
            print("Enter a message to send (or type 'exit' to disconnect):\n")

            while True:
                message = input("Client > ").strip()

                # Graceful exit command
                if message.lower() == "exit":
                    print("[DISCONNECTING] Closing connection to server...")
                    break

                if not message:
                    continue

                # Encode string to bytes and transmit completely
                client_socket.sendall(message.encode("utf-8"))

                # Wait for the server's response
                data = client_socket.recv(BUFFER_SIZE)
                if not data:
                    print("[DISCONNECTED] Server closed the connection.")
                    break

                print(f"Server > {data.decode('utf-8')}\n")

        except ConnectionRefusedError:
            print(f"[ERROR] Connection refused. Ensure the server is running on {HOST}:{PORT}.")
        except socket.timeout:
            print("[ERROR] Connection attempt timed out.")
        except socket.error as err:
            print(f"[SOCKET ERROR] {err}")
        except KeyboardInterrupt:
            print("\n[SHUTDOWN] Client interrupted by user. Closing...")


if __name__ == "__main__":
    start_client()
