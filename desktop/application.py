"""Provide the desktop interface for the topology generator."""

import tkinter # as tk
from tkinter import ttk


class Application:
    """Manage the desktop application and its interface."""

    # -- INITIALIZATION ------------------------------------------------------------------------------------------------
    def __init__(self) -> None:
        """Initialize and configure the main application window."""

        # Create the main application window.
        self.window = tkinter.Tk()

        # Set the window title.
        self.window.title("Graph Generator")

        # Set the initial window dimensions.
        self.window.geometry("2256x1504")

        # Set the initial window to full screen.
        self.window.attributes("-fullscreen", True)

        # Set the minimum window dimensions.
        self.window.minsize(720, 480)

        # Enable horizontal and vertical resizing.
        self.window.resizable(True, True)

        # Set the window background color.
        self.window.configure(bg="#161C25")

        # Exit full-screen on pressing 'Escape'
        self.window.bind("<Escape>", lambda event: self.window.attributes('-fullscreen', False))


    # -- RUN -----------------------------------------------------------------------------------------------------------
    def run(self) -> None:
        """Start the desktop application's event loop."""

        # Start processing application events.
        self.window.mainloop()


    # -- CREATE LAYOUT -------------------------------------------------------------------------------------------------
    def create_layout(self) -> None:
        """Create and position the primary application containers."""

        # Configure the main window's grid.
        self.window.grid_rowconfigure(index=0, weight=0, minsize=50)
        self.window.grid_rowconfigure(index=1, weight=1)
        self.window.grid_rowconfigure(index=2, weight=0, minsize=50)

        self.window.grid_columnconfigure(index=0, weight=1)

        # Create and position the header frame within the main window.
        self.header_frame = tkinter.Frame(master=self.window, bg="#304C70")
        self.header_frame.grid(row=0, column=0, columnspan=1, sticky="nsew")

        # Create and position the content frame within the main window.
        self.content_frame = tkinter.Frame(master=self.window, bg="#212D3C")
        self.content_frame.grid(row=1, column=0, columnspan=1, sticky="nsew", padx=8, pady=8)
        # Create and position the status frame within the main window.
        self.status_frame = tkinter.Frame(master=self.window, bg="#212D3C")
        self.status_frame.grid(row=2, column=0, columnspan=1, sticky="nsew")

        # Configure the content frame's grid.
        self.content_frame.grid_rowconfigure(index=0, weight=1)
        self.content_frame.grid_columnconfigure(index=0, weight=0, minsize=300)
        self.content_frame.grid_columnconfigure(index=1, weight=1)

        # Create and position the policy frame within the content frame.
        self.content_frame_policy = tkinter.Frame(master=self.content_frame, bg="#212D3C")
        self.content_frame_policy.grid(row=0, column=0, columnspan=1, sticky="nsew")

        # Create and position the graph frame within the content frame.
        self.content_frame_graph = tkinter.Frame(master=self.content_frame, bg="#101C2C")
        self.content_frame_graph.grid(row=0, column=1, columnspan=1, sticky="nsew")


    # -- CREATE HEADER -------------------------------------------------------------------------------------------------
    def create_header(self) -> None:
        """Create and position the header widgets."""

        # Configure the header frame's grid.
        self.header_frame.grid_rowconfigure(index=0, weight=1)
        self.header_frame.grid_columnconfigure(index=0, weight=1, minsize=50)
        self.header_frame.grid_columnconfigure(index=1, weight=0)

        # Create and position the application title.
        self.header_label = tkinter.Label(
            master=self.header_frame,
            text="Topology Generator",
            anchor="w",
            bg="#142438",
            fg="white"
        )
        self.header_label.grid(
            row=0,
            column=0,
            columnspan=1,
            sticky="nsew",
            padx=8,
            pady=8
        )

        # Create and position the topology generation button.
        self.header_button = tkinter.Button(
            master=self.header_frame,
            text="Generate Topology",
            bg="#2563EB",
            fg="white"
        )
        self.header_button.grid(
            row=0,
            column=1,
            columnspan=1,
            sticky="e",
            padx=8
        )


    # -- CREATE POLICY CONTROLS ----------------------------------------------------------------------------------------
    def create_policy_controls(self) -> None:
        """Create and position the topology policy controls."""

        # Configure the policy frame's grid.
        self.content_frame_policy.grid_columnconfigure(index=0, weight=1)
        self.content_frame_policy.grid_columnconfigure(index=1, weight=0, minsize=50)

        # Create and position the policy section title.
        self.policy_title_label = tkinter.Label(
            master=self.content_frame_policy,
            text="Policy Controls",
            anchor="w",
            bg="#142438",
            fg="white",
            padx=10,
            pady=10
        )

        self.policy_title_label.grid(
            row=0,
            column=0,
            columnspan=2,
            sticky="nsew",
            padx=12,
            pady=12
        )

        # Create and position the randomization label.
        self.policy_randomization_label = tkinter.Label(
            master=self.content_frame_policy,
            text="Randomization",
            anchor="w",
            bg="#142438",
            fg="white"
        )

        self.policy_randomization_label.grid(
            row=1,
            column=0,
            columnspan=1,
            sticky="nsew",
            padx=10,
            pady=10
        )

        # Create and position the seed input label.
        self.policy_seed_label = tkinter.Label(
            master=self.content_frame_policy,
            text="Seed",
            anchor="w",
            bg="#142438",
            fg="white"
        )

        self.policy_seed_label.grid(
            row=2,
            column=0,
            columnspan=1,
            sticky="nsew",
            padx=10,
            pady=10
        )

        # Create and position the seed input box.
        self.policy_entry_label = tkinter.Entry(
            master=self.content_frame_policy,
        )

        self.policy_entry_label.grid(
            row=3,
            column=0,
            columnspan=1,
            sticky="nsew",
            padx=10,
            pady=10
        )



        # Create and position the topology seed controls.

        # Create and position the node count controls.

        # Create and position the node degree controls.

        # Create and position the degree distribution controls.