class PipelineError(Exception):
    pass
class ValidationError(PipelineError):
    pass
class TransformationError(PipelineError):
    pass
class OutputError(PipelineError):
    pass
