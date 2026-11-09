# -*- coding: mbcs -*-
#
# Abaqus/CAE Release 2022 replay file
# Internal Version: 2021_09_15-19.57.30 176069
# Run by Aditya on Sat Apr 18 15:56:53 2026
#

# from driverUtils import executeOnCaeGraphicsStartup
# executeOnCaeGraphicsStartup()
#: Executing "onCaeGraphicsStartup()" in the site directory ...
from abaqus import *
from abaqusConstants import *
session.Viewport(name='Viewport: 1', origin=(1.16602, 1.16667), width=171.637, 
    height=115.733)
session.viewports['Viewport: 1'].makeCurrent()
from driverUtils import executeOnCaeStartup
executeOnCaeStartup()
execfile('00_Script_new_impact_sim_w_imperfection.py', __main__.__dict__)
#: Current working directory: C:\temp
#: Directory alredy exist.
#: Current working directory: C:\temp
#: Current working directory: C:\temp\CB_Impact_All_variation
#: The model "Dy_Model-1" has been created.
#: The interaction property "Frictional" has been created.
#: The interaction "Gen_Self" has been created.
#: The model database has been saved to "C:\temp\CB_Impact_All_variation\Rect_Crashbox_dy_impact.cae".
#: Model: C:/temp/CB_Impact_All_variation/Dynamic_Job-1.odb
#: Number of Assemblies:         1
#: Number of Assembly instances: 0
#: Number of Part instances:     3
#: Number of Meshes:             3
#: Number of Element Sets:       6
#: Number of Node Sets:          8
#: Number of Steps:              1
#: The model "Dy_Model-2" has been created.
#: The interaction property "Frictional" has been created.
#: The interaction "Gen_Self" has been created.
#: The model database has been saved to "C:\temp\CB_Impact_All_variation\Rect_Crashbox_dy_impact.cae".
#: Model: C:/temp/CB_Impact_All_variation/Dynamic_Job-2.odb
#: Number of Assemblies:         1
#: Number of Assembly instances: 0
#: Number of Part instances:     3
#: Number of Meshes:             3
#: Number of Element Sets:       6
#: Number of Node Sets:          8
#: Number of Steps:              1
#: The model "Dy_Model-3" has been created.
#: The interaction property "Frictional" has been created.
#: The interaction "Gen_Self" has been created.
#: The model database has been saved to "C:\temp\CB_Impact_All_variation\Rect_Crashbox_dy_impact.cae".
#: Model: C:/temp/CB_Impact_All_variation/Dynamic_Job-3.odb
#: Number of Assemblies:         1
#: Number of Assembly instances: 0
#: Number of Part instances:     3
#: Number of Meshes:             3
#: Number of Element Sets:       6
#: Number of Node Sets:          8
#: Number of Steps:              1
print 'RT script done'
#: RT script done
