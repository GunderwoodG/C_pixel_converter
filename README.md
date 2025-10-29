# C_pixel_converter
Converts custom images to pixel and palette format for MSP432 format

# Getting Started
1) You will need Python installed
2) Optional (but recommended) create a virtual environment. There are many ways to do this (chatGPT/Copilot can instruct you).
  - Method 1:
      a) Open VS code
      b) In a new terminal, run the python command "py -3.11 -m - venv image_venv". Note: you do NOT have to use version 3.11, I just have two version on my comupter            and prefer using 3.11.
      c) cd to the folder you have this project contained in a run it!
3) Move the image you want to convert into the folder/directory the python script is contained in.
4) Edit this line with the name of the file you want to change: INPUT_IMAGE = "hokie_e.png"     # Replace with your image file
5) The output file is a C file that you can copy/cut directly into Code Composer Studio
6) You will need to include the "#include <ti/grlib/grlib.h>" library at the top of the C file.
7) In your application.h or main.c file, declare "extern const Graphics_Image hokie8BPP_UNCOMP;"
8) Use "Graphics_drawImage((const Graphics_Context *)&hal_p->g_sContext, &hokie8BPP_UNCOMP, 40, 60);" to display your 8-bit image! (You can chang ehte location, file name, and graphics context to match your implementation).
