import arcade

from start_view import TITLE, StartView


WIDTH = 960
HEIGHT = 540


if __name__ == "__main__":
    window = arcade.Window(WIDTH, HEIGHT, TITLE)
    window.show_view(StartView(window))
    arcade.run()