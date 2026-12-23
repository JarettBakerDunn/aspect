# It is recommended to run this script using the conda environment provided in 
# contrib/python/env-py_aspect.yml.

import pyvista as pv
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from cmcrameri import cm # Fabio Crameri's color maps
import numpy as np
import matplotlib.image as mpimg
from aspect_pyvista import render_2d, add_arrow_glyphs
import os
import sys

pv.set_plot_theme("document")

mesh_1 = pv.read("../output/solution/solution-00000.pvtu")
mesh_2 = pv.read("../output/solution/solution-00000.pvtu")
mesh_3 = pv.read("../output/solution/solution-00000.pvtu")

# Define properties for the scalar bar arguments
sargs1 = dict(
    width=0.2,
    height=0.6,
    label_font_size=22,
    title_font_size=22,
    color="black",
    position_x=0.0,
    position_y=0.26,
    vertical=True
)

output = "../doc/solkz-solution.png"
output_pressure = "../doc/solkz-solution-pressure.png"
output_viscocity = "../doc/solkz-solution-viscosity.png"
plotter,mesh_1 = render_2d(mesh_1,scalars="density",grid_enable=False,sargs=sargs1,window_size=(1024,900),x_title="X Axis",y_title="Y Axis",n_x_labels=5,n_y_labels=5,axisFormat="%.1f",scalarbar_enable=True)
add_arrow_glyphs(plotter, mesh_1,arrows_scale=(0.02,0.14))
img = plotter.screenshot(return_img=True)
plotter.close()
mpimg.imsave(output, img)

plotter,mesh_2 = render_2d(mesh_2,scalars="p",grid_enable=False,sargs=sargs1,window_size=(1024,900),x_title="X Axis",y_title="Y Axis",n_x_labels=5,n_y_labels=5,axisFormat="%.1f",scalarbar_enable=True)
img = plotter.screenshot(return_img=True)
plotter.close()
mpimg.imsave(output_pressure, img)

plotter,mesh_3 = render_2d(mesh_3,scalars="viscosity",grid_enable=False,sargs=sargs1,window_size=(1024,900),x_title="X Axis",y_title="Y Axis",n_x_labels=5,n_y_labels=5,axisFormat="%.1f",scalarbar_enable=True,log_scale=True)
add_arrow_glyphs(plotter, mesh_3,arrows_scale=(0.02,0.14))
img = plotter.screenshot(return_img=True)
plotter.close()
mpimg.imsave(output_viscocity, img)
