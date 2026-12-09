FROM ros2_fossbot_edu:latest

USER root

SHELL ["/bin/bash", "-c"]

RUN mkdir -p /interface_ws/src && \
    chown -R fossbot:fossbot /interface_ws

WORKDIR /interface_ws

COPY --chown=fossbot:fossbot . /interface_ws/src/fossbot_interface/

USER fossbot

RUN source /opt/ros/jazzy/setup.bash && \
    colcon build --packages-select fossbot_interface
