from prefect import flow, get_run_logger, task

from data_validation import get_run
from tools_workflows import discover_workflows

sequenced_workflows = discover_workflows()   # need to topologically sort discovered workflows !!!
# | {       # example for now of how to override specific workflows for custom integrations
#     "timepix_conversion": timepix_xpcs   
# }

@task
def automation_workflows(run, invoked_workflows):
    common = invoked_workflows.get('common',{})
    for workflow, call in sequenced_workflows.items():
        if (config := invoked_workflows.get(workflow)):
            call(run, common, workflow.schema(config))


@flow
def processing_flow(ref, api_key=None):
    """
    Prefect flow to do processing on a BlueSky run.

    Parameters
    ----------
    ref : int, str
        reference to BlueSky. It can be scan_id, uid or index
    """
    logger = get_run_logger()
    # Grab the BlueSky run
    run = get_run(ref, api_key=api_key)
    # Grab the full uid for logging purposes
    if "workflows" in run.start:
        automation_workflows(run,run.start['workflows'])
    full_uid = run.start["uid"]
    logger.info(f"{full_uid = }")
    logger.info("Do something with this uid")
    logger.info("Now do something else with this uid")

