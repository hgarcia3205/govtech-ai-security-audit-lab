# GovTech AI Security Audit Lab

AI-assisted cybersecurity audit platform built inside a VirtualBox homelab environment.

## Overview

This project combines:

- OPNsense firewall segmentation
- Linux Mint analysis workstation
- Kali Linux security testing
- Metasploitable vulnerable target
- Python automation
- AI-assisted audit analysis using Claude

The goal is to simulate defensive cybersecurity workflows including:
- vulnerability assessment
- network auditing
- risk analysis
- AI-generated reporting
- security operations concepts

## Lab Architecture

Internet
|
OPNsense WAN
|
OPNsense LAN (192.168.10.1)
|
Internal Network (intnet)
| | |
Linux Mint Kali Metasploitable

## Features

- Automated Nmap scanning
- AI-generated audit reports
- Internal network segmentation
- OPNsense integration
- Python automation
- Service discovery analysis

## Technologies Used

- Python
- OPNsense
- Linux Mint
- Kali Linux
- VirtualBox
- Nmap
- Anthropic API

## Ethical Use Statement

This project is intended strictly for authorized lab environments owned and controlled by the operator.

No unauthorized scanning or exploitation is performed.

## Future Enhancements

- Wazuh SIEM integration
- OPNsense log ingestion
- AI-powered anomaly detection
- Automated compliance reporting
- Dashboard visualization
