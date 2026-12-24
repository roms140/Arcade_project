import arcade

WIDTH = 960
HEIGHT = 540
TITLE = "Два этажа"
BACKGROUND_COLOR = arcade.color.EERIE_BLACK


class StartWindow(arcade.Window):
    def __init__(self):
        super().__init__(WIDTH, HEIGHT, TITLE)
        self.background_color = BACKGROUND_COLOR
        self.show_controls = False
        self.title_text = arcade.Text(TITLE, WIDTH // 2, 280, arcade.color.WHITE,
                                      font_size=45, bold=True, anchor_x="center", anchor_y="center")
        self.controls_text = arcade.Text("Стрелки - шаг     Пробел - смена этажа     F - рычаг     Esc - выход",
                                         WIDTH // 2, 210, arcade.color.LIGHT_GRAY,
                                         font_size=16, anchor_x="center", anchor_y="center")
        self.replace_icon_text = arcade.Text("[ Space ]",
                                             WIDTH // 2, 310, arcade.color.LIGHT_GRAY,
                                             font_size=16, anchor_x="center", anchor_y="center")
        self.first_floor_active = True

    def on_draw(self):
        self.clear()
        first_color = arcade.color.LIGHT_SLATE_GRAY
        second_color = arcade.color.LIGHT_SLATE_GRAY

        if self.first_floor_active:
            first_color = arcade.color.GOLD
        else:
            second_color = arcade.color.SKY_BLUE

        self.draw_floor_icon(WIDTH / 2 - 70, 330, first_color)
        self.draw_floor_icon(WIDTH / 2 + 8, 330, second_color)
        self.title_text.draw()
        self.controls_text.draw()
        self.replace_icon_text.draw()

    def draw_floor_icon(self, left, bottom, color_center):
        tile_size = 18
        gap = 4

        for row in range(3):
            for column in range(3):
                x = left + column * (tile_size + gap)
                y = bottom + row * (tile_size + gap)
                color = arcade.color.LIGHT_SLATE_GRAY
                if row == 1 and column == 1:
                    color = color_center
                arcade.draw_lbwh_rectangle_filled(
                    x, y, tile_size, tile_size, color)

    def on_key_press(self, key, modifiers):
        if key == arcade.key.ESCAPE:
            self.close()
        elif key == arcade.key.SPACE:
            self.first_floor_active = not self.first_floor_active


if __name__ == "__main__":
    StartWindow()
    arcade.run()
