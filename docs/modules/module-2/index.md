---
sidebar_position: 2
---

# Module 2: Robotic Nervous System (ROS 2)

## Learning Objectives

By the end of this module, you will understand:

- ROS 2 architecture and core concepts (nodes, topics, services, actions)
- The role of middleware in humanoid robotics
- How Python agents connect to ROS systems
- URDF for humanoid robot description

## Introduction to ROS 2

Robot Operating System 2 (ROS 2) provides the middleware infrastructure that enables different components of a robotic system to communicate with each other. In the context of humanoid robotics, ROS 2 serves as the "nervous system" that connects sensors, actuators, and cognitive systems.

### Core Concepts

- **Nodes**: Individual processes that perform computation
- **Topics**: Named buses over which nodes exchange messages
- **Services**: Synchronous request/response communication
- **Actions**: Asynchronous goal-oriented communication

## ROS 2 Architecture

ROS 2 uses a distributed architecture where nodes can run on the same or different machines. This is particularly important for humanoid robots where computation might be distributed across different hardware components.

### The Sensor → Decision → Actuator Flow

In humanoid robotics, the typical flow is:

1. Sensors publish data to topics
2. Processing nodes subscribe to sensor data
3. Decision-making nodes process the information
4. Actuator commands are published to control joints

## Python Agent to ROS Bridge

Python agents can connect to ROS systems using the `rclpy` library, which provides Python bindings for ROS 2. This enables AI systems written in Python to interface directly with robotic hardware.

### Key Components

- **rclpy**: Python client library for ROS 2
- **Message types**: Standardized data structures for communication
- **Launch files**: Configuration for starting multiple nodes together

## Content Structure

This module covers ROS 2 fundamentals in detail:

- [ROS 2 Overview](./ros2-overview.mdx) - Core concepts and architecture
- [Nodes, Topics, Services, and Actions](./nodes-topics-actions.mdx) - Communication patterns
- [Humanoid Control](./humanoid-control.mdx) - Control systems for humanoid robots

![ROS 2 Architecture](pathname:///docs/assets/diagrams/ros2-architecture.png)

## References & Validation

All concepts in this module are supported by peer-reviewed research and official ROS 2 documentation.

### Next Steps

Continue to [Module 3: Digital Twin (Gazebo & Unity)](/docs/modules/module-3/) to learn about simulation environments for humanoid robotics.