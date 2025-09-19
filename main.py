import argparse
from game import GameLogic
from network import NetworkPeer
from gui import TicTacToeGUI

def main():
    # Start the game, network, and GUI
    parser = argparse.ArgumentParser()
    parser.add_argument('--host', default='127.0.0.1')
    parser.add_argument('--port', type=int, default=5000)
    parser.add_argument('--connect', help='host:port of peer to connect to')
    args = parser.parse_args()

    game = GameLogic()
    network = NetworkPeer(args.host, args.port)
    gui = TicTacToeGUI(game, network)

    def on_message(message):
        # Register callback to handle incoming network messages
        gui.handle_network_message(message)
    network.on_message = on_message

    network.start_server()
    if args.connect:
        host, port = args.connect.split(':')
        network.connect_to_peer(host, int(port))
        gui.gui_player = 'O'
    else:
        gui.gui_player = 'X'
    gui.start()

if __name__ == "__main__":
    main()