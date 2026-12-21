FROM python:3.12-slim
WORKDIR /app
COPY hello_agent ./hello_agent
RUN useradd -r agent
USER agent
ENV PORT=8080 AGENT_MODE=mock
EXPOSE 8080
CMD ["python", "-m", "hello_agent.agent"]
