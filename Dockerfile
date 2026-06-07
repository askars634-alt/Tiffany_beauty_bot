FROM ubuntu:latest
LABEL authors="askar"

ENTRYPOINT ["top", "-b"]