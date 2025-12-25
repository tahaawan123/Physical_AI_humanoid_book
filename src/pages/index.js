import React from 'react';
import clsx from 'clsx';
import Link from '@docusaurus/Link';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import Layout from '@theme/Layout';

import styles from './index.module.css';

function HomepageHeader() {
  const {siteConfig} = useDocusaurusContext();
  return (
    <header className={clsx('hero hero--primary', styles.heroBanner)}>
      <div className="container">
        <h1 className="hero__title">{siteConfig.title}</h1>
        <p className="hero__subtitle">{siteConfig.tagline}</p>
        <div className={styles.buttons}>
          <Link
            className="button button--secondary button--lg"
            to="/docs/introduction">
            Get Started
          </Link>
        </div>
      </div>
    </header>
  );
}

function ModuleCard({ title, subtitle, description, topics, link, logo, color = "#25c2a0" }) {
  return (
    <div className="col col--3 padding--sm">
      <div className="card">
        <div className="card__header">
          <div className="module-card-logo-container" style={{ borderColor: color }}>
            <img
              src={logo}
              alt={`${title} logo`}
              className="module-card-logo"
            />
          </div>
          <h3 style={{ color: color }}>{title}</h3>
          <small>{subtitle}</small>
        </div>
        <div className="card__body">
          <p>
            {description}
          </p>
          <ul>
            {topics.map((topic, index) => (
              <li key={index}>{topic}</li>
            ))}
          </ul>
        </div>
        <div className="card__footer">
          <Link className="button button--primary" to={link}>
            Explore Module
          </Link>
        </div>
      </div>
    </div>
  );
}

export default function Home() {
  const {siteConfig} = useDocusaurusContext();

  const modules = [
    {
      title: "Module 1: ROS 2",
      subtitle: "Robotic Nervous System",
      description: "Master ROS 2 architecture and learn how to bridge Python AI agents with robotic systems. Understand nodes, topics, services, and actions that form the backbone of modern robotics.",
      topics: [
        "ROS 2 core concepts and architecture",
        "Node communication patterns",
        "Python client library (rclpy)",
        "Real-time control systems"
      ],
      link: "/docs/modules/module-1/",
      logo: "https://tknika.eus/wp-content/uploads/2022/10/ros.png",
      color: "#FF4081"
    },
    {
      title: "Module 2: Gazebo & Unity",
      subtitle: "Digital Twin Environments",
      description: "Explore physics simulation environments and digital twin concepts for safe robot development. Learn to create realistic virtual environments for testing and training.",
      topics: [
        "Gazebo physics engine integration",
        "Unity 3D simulation environments",
        "Sensor simulation and calibration",
        "Sim-to-real transfer techniques"
      ],
      link: "/docs/modules/module-2/",
      logo: "https://media.licdn.com/dms/image/v2/D4E22AQF5BJEY8d4LpA/feedshare-shrink_2048_1536/B4EZhHHf9TGcAs-/0/1753539805476?e=2147483647&v=beta&t=Y61MJnszEpSoGNViOdgoAh84nasjdACdu20ZEm7cYCk",
      color: "#2196F3"
    },
    {
      title: "Module 3: NVIDIA Isaac",
      subtitle: "AI-Robot Brain",
      description: "Understand NVIDIA Isaac architecture for AI-powered robotics. Learn to leverage GPU computing for real-time perception, planning, and control of humanoid robots.",
      topics: [
        "NVIDIA Isaac ROS framework",
        "Perception pipelines",
        "GPU-accelerated computing",
        "Real-time inference"
      ],
      link: "/docs/modules/module-3/",
      logo: "https://assets.nvidiagrid.net/ngc/logos/Isaac.png",
      color: "#4CAF50"
    },
    {
      title: "Module 4: VLA",
      subtitle: "Vision-Language-Action",
      description: "Master Vision-Language-Action systems that connect vision, language, and action. Build robots that understand natural language commands and execute physical actions.",
      topics: [
        "Vision-Language models (VLMs)",
        "Embodied AI systems",
        "Human-robot interaction",
        "Grounded language understanding"
      ],
      link: "/docs/modules/module-4/",
      logo: "https://vla-survey.github.io/data/overview.png",
      color: "#FF9800"
    }
  ];

  return (
    <Layout
      title={`Home`}
      description="Physical AI & Humanoid Robotics - An AI-Native Technical Book">
      <HomepageHeader />
      <main>
        <section className={styles.features}>
          <div className="container">
            <div className="row">
              {modules.map((module, index) => (
                <ModuleCard key={index} {...module} />
              ))}
            </div>
          </div>
        </section>
      </main>
    </Layout>
  );
}