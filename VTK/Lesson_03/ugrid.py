###############################################################################
#       						Poligonal.py
###############################################################################

# Imports
import vtk

# tetra
coords = [[0,0,0], [1,0,0], [0.5,1,0], [0.5,0.5,1]]
aTetra = [0,1,2,3]

#################################
# VTKUnstructuredGrid Definition
Ugrid = vtk.vtkUnstructuredGrid()
points = vtk.vtkPoints()

# Vertex  
for i in range(len(coords)):
    points.InsertPoint(i,coords[i])

# Cell
Ugrid.InsertNextCell(vtk.VTK_TETRA,4,aTetra)

Ugrid.SetPoints(points)

# Mapper and actor
UGriMapper = vtk.vtkDataSetMapper()
UGriMapper.SetInputData(Ugrid)

UgridActor = vtk.vtkActor()
UgridActor.SetMapper(UGriMapper)

# Creation of renderer, render window, and interactor.
ren1 = vtk.vtkRenderer()
renWin = vtk.vtkRenderWindow()
renWin.AddRenderer(ren1)

iren = vtk.vtkRenderWindowInteractor()
iren.SetRenderWindow(renWin)

ren1.AddActor(UgridActor)
ren1.SetBackground(1.0, 0.55, 0.41) 
 
# render
renWin.Render()  

# Start of interaction
iren.Start()

