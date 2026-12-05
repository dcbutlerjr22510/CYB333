python
import socket

# Configuration constants
HOST = "127.0.0.1"  # Localhost (loopback interface)
PORT = 65432        # Non-privileged port (> 1023)
BUFFER_SIZE = 1024  # Maximum bytes to read per recv() call


def start_server() -> None:
    """Initialize and run a TCP echo server."""
    # Create an IPv4 (AF_INET), TCP (SOCK_STREAM) socket
    # The 'with' statement guarantees the socket closes automatically upon exit
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        # Allow immediate reuse of the port after server shutdown
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

        try:
            # Bind socket to the host IP and port, then start listening
            server_socket.bind((HOST, PORT))
            server_socket.listen(1)
            print(f"[LISTENING] Server is listening on {HOST}:{PORT}...")

            # Block and wait for an incoming client connection
            conn, addr = server_socket.accept()

            # Use a context manager to ensure the client socket closes properly
            with conn:
                print(f"[CONNECTED] Client connected from {addr}")

                while True:
                    # Receive data from the client
                    data = conn.recv(BUFFER_SIZE)

                    # Empty bytes indicate the client closed the connection
                    if not data:
                        print(f"[DISCONNECTED] Client {addr} closed the connection.")
                        break

                    message = data.decode("utf-8")
                    print(f"[RECEIVED] From {addr}: {message}")

                    # Process the message and send a response back to the client
                    response = f"Server acknowledgment: '{message}' received."
                    conn.sendall(response.encode("utf-8"))
                    print(f"[SENT] Response sent to {addr}")

        except socket.error as err:
            print(f"[SOCKET ERROR] {err}")
        except KeyboardInterrupt:
            print("\n[SHUTDOWN] Server interrupted by user. Closing...")


if __name__ == "__main__":
    start_server()
