import time
import logging
import random
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor, ConsoleSpanExporter
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.resources import Resource

# Suppress verbose OTLP transport error logs to keep terminal clean during demo
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logging.getLogger("opentelemetry.exporter.otlp.proto.grpc.exporter").setLevel(logging.ERROR)

resource = Resource.create(attributes={"service.name": "soc-observability-engine"})
provider = TracerProvider(resource=resource)

# Try connecting to OTLP collector, fallback safely to Console if backend is still booting
try:
    otlp_exporter = OTLPSpanExporter(endpoint="localhost:4317", insecure=True)
    processor = BatchSpanProcessor(otlp_exporter)
    provider.add_span_processor(processor)
    logging.info("Telemetry initialized. OTLP Exporter pointing to: localhost:4317")
except Exception as e:
    logging.warning(f"OTLP Collector unavailable, using Console exporter fallback: {e}")
    provider.add_span_processor(BatchSpanProcessor(ConsoleSpanExporter()))

trace.set_tracer_provider(provider)
tracer = trace.get_tracer("soc.orchestrator")

LOG_TYPES = ["file_access", "api_request", "login_attempt", "port_scan"]

def run_pipeline():
    logging.info("Starting SOC Orchestrator Pipeline...")
    for _ in range(20):
        log_type = random.choice(LOG_TYPES)
        with tracer.start_as_current_span(f"analyze_{log_type}") as span:
            span.set_attribute("log.type", log_type)
            span.set_attribute("threat.level", "Error")
            logging.info(f"Ingested Log: {log_type} -> Threat Level Analyzed")
        time.sleep(1)
    logging.info("SOC Orchestrator completed simulation loop.")

if __name__ == "__main__":
    run_pipeline()