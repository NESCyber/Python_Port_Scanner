import customtkinter as ctk
import socket

root = ctk.CTk()
root.title("Port Scanner")
root.geometry("500x620")


def parse_port(port_input):

    if "-" in port_input:

        start, end = port_input.split("-")

        start = int(start)
        end = int(end)

        return range(start, end + 1)

    else:

        port = int(port_input)

        return [port]

def Scan_Port():

    target_ip = ip_entry.get().strip()
    port_input = port_entry.get().strip()

    # Clear old results
    result_box.delete("1.0", "end")

    # Convert the user's input into ports
    ports = parse_port(port_input)

    # Check if port input is invalid
    if ports is None:
        result_box.insert(
            "end",
            "Invalid port or port range.\n"
        )
        return

    # Check whether the target exists
    try:
        socket.gethostbyname(target_ip)

    except socket.gaierror:
        result_box.insert(
            "end",
            "Invalid IP address or hostname.\n"
        )
        return

    result_box.insert(
        "end",
        f"Scanning {target_ip}...\n\n"
    )

    # Scan every port
    for port in ports:

        sock = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )

        sock.settimeout(1)

        try:

            sock.connect((target_ip, port))

            result_box.insert(
                "end",
                f"Port {port}: OPEN\n"
            )

        except ConnectionRefusedError:

            result_box.insert(
                "end",
                f"Port {port}: CLOSED\n"
            )

        except socket.timeout:

            result_box.insert(
                "end",
                f"Port {port}: TIMEOUT\n"
            )

        finally:

            sock.close()

    result_box.insert(
        "end",
        "\nScan complete.\n"
    )
    
    
header_label = ctk.CTkLabel(root, text="Python Port Scanner", font=("Comic Sans MS", 20))
header_label.pack(pady = 30)

ip_entry = ctk.CTkEntry(root, placeholder_text="Target ip/ Host Name", font=("Tahoma", 15), width=300)
ip_entry.pack(pady=40)


port_entry = ctk.CTkEntry(root, placeholder_text="Port / Port Range", font=("Tahoma", 15), width=300)
port_entry.pack(pady=0)

btn = ctk.CTkButton(root, text="Scan Port", font=("Tahoma", 20), width=200, fg_color="red", hover_color="darkred", text_color="black", command=Scan_Port)
btn.pack(pady=20)

frame = ctk.CTkFrame(root, width = 450, height = 300)
frame.pack()

result_box = ctk.CTkTextbox(
    frame,
    width=420,
    height=270
)

result_box.pack(
    padx=15,
    pady=15
)

root.mainloop()


