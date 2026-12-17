from chxtools.timepix import gen_images_from_dataset, load_from_scan
from prefect import flow, task


@task
def timepix_xpcs(run,common,config):
    #future function to cleanly combine analysis calls into an eager execution formula
    ...
