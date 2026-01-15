#include <raylib.h>
#include <stdio.h>

#define WIDTH 1920
#define HEIGHT 1080
#define CELL_SIZE 20
#define GRID_WIDTH (WIDTH/CELL_SIZE)
#define GRID_HEIGHT (HEIGHT/CELL_SIZE)

int grid[GRID_HEIGHT][GRID_WIDTH] = {0};
int next_grid[GRID_HEIGHT][GRID_WIDTH] = {0};

void draw_grid()
{
  for (int i=0; i<GRID_WIDTH; i++)
  {
    Vector2 start_v = {i*CELL_SIZE, 0};
    Vector2 end_v = {i*CELL_SIZE, HEIGHT};
    DrawLineV(start_v, end_v, LIGHTGRAY);
  }
  for (int i=0; i<GRID_HEIGHT; i++)
  {
    Vector2 start_h = {0, i*CELL_SIZE};
    Vector2 end_h = {WIDTH, i*CELL_SIZE};
    DrawLineV(start_h, end_h, LIGHTGRAY);
  }
  for (int x=0; x<GRID_WIDTH; x++)
  {
    for (int y=0; y<GRID_HEIGHT; y++)
    {
      if (grid[y][x])
      {
        DrawRectangle(x*CELL_SIZE, y*CELL_SIZE, CELL_SIZE, CELL_SIZE, RED);
      }
    }
  }
}

int count_neighbors(int x, int y)
{
  int count = 0;
  for (int dy=-1; dy<=1; dy++)
  {
    for (int dx=-1; dx<=1; dx++)
    {
      if (dx == 0 && dy == 0) continue;

      int nx = x + dx;
      int ny = y + dy;

      if (nx >= 0 && nx < GRID_WIDTH && ny >= 0 && ny < GRID_HEIGHT)
      {
        count += grid[ny][nx];
      }
    }
  }
  return count;
}

void update_grid()
{
  for (int x=0; x<GRID_WIDTH; x++)
  {
    for (int y=0; y<GRID_HEIGHT; y++)
    {
      int neighbors = count_neighbors(x, y);

      if (grid[y][x]) // Cell is alive
      {
        next_grid[y][x] = (neighbors == 2 || neighbors == 3) ? 1 : 0;
      } else {  // Cell is dead
        next_grid[y][x] = (neighbors == 3) ? 1 : 0;
      }
    }
  }
  //Copy back the grid
  for (int x=0; x<GRID_WIDTH; x++)
  {
    for (int y=0; y<GRID_HEIGHT; y++)
    {
      grid[y][x] = next_grid[y][x];
    }
  }
}

int main()
{
  InitWindow(WIDTH, HEIGHT, "Conway's Game of Life");
  SetTargetFPS(10);

  Vector2 mouse_pos;
  int grid_x, grid_y;
  int running = 0;

  while (!WindowShouldClose())
  {
    if (IsMouseButtonPressed(MOUSE_LEFT_BUTTON))
    {
      mouse_pos = GetMousePosition();
      grid_x = mouse_pos.x/CELL_SIZE;
      grid_y = mouse_pos.y/CELL_SIZE;
      grid[grid_y][grid_x] = !grid[grid_y][grid_x];
    }

    if (IsKeyPressed(KEY_SPACE)) running = !running;

    BeginDrawing();

      ClearBackground(BLACK);
      draw_grid();
      // Simulation loop
      if (running)
      {
        DrawText("Running", 10, 10, 50, GREEN);
        update_grid();
      }

    EndDrawing();

  }

  CloseWindow();
  return 0;
}
