#include "raylib.h"

#define WIDTH 900
#define HEIGHT 600

#define RECT_W 200
#define RECT_H 200

int main()
{
  InitWindow(WIDTH, HEIGHT, "Spinning Rectangle");

  SetTargetFPS(60);

  Rectangle rect = {WIDTH/2, HEIGHT/2, RECT_W, RECT_H};
  Vector2 origin = {RECT_W/2, RECT_H/2};

  float angle = 0;

  while (!WindowShouldClose())  // Detect window close, OR ESC KEY PRESSED
  {
    BeginDrawing();

    ClearBackground(LIGHTGRAY);
    //DrawRectangle(WIDTH/2-RECT_W/2, HEIGHT/2-RECT_H/2, RECT_W, RECT_H, BLUE);  // Centered rect
    DrawRectanglePro(rect, origin, angle, RED);

    EndDrawing();

    angle += 1;
  }

  CloseWindow();

  return 0;
}
