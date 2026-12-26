"""Observability with OpenTelemetry (see ADR 0012)."""
from opentelemetry import trace

_configured = False


def setup_tracing(service_name: str = "hybrid-rag") -> None:
    global _configured
    if _configured:
        return
    from hybrid_rag.config import get_settings

    endpoint = get_settings().otel_exporter_otlp_endpoint
    if endpoint:
        from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
        from opentelemetry.sdk.resources import Resource
        from opentelemetry.sdk.trace import TracerProvider
        from opentelemetry.sdk.trace.export import BatchSpanProcessor

        provider = TracerProvider(resource=Resource.create({"service.name": service_name}))
        provider.add_span_processor(BatchSpanProcessor(OTLPSpanExporter(endpoint=endpoint, insecure=True)))
        trace.set_tracer_provider(provider)
    _configured = True


tracer = trace.get_tracer("hybrid_rag")
