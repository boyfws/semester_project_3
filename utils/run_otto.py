import papermill as pm


for seed in range(14):
    pm.execute_notebook(
        '/home/coder/otto-course.ipynb',
        f'/home/coder/runs/otto-course_seed_{seed}.ipynb',
        parameters={"seed": seed},
        kernel_name='py310_tabm' 
    )