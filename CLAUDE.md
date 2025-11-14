# CLAUDE.md - AI Assistant Guide for Cloud Repository

> **Last Updated:** 2025-11-14
> **Repository:** emme3dtech-hash/Cloud
> **Purpose:** Guide for AI assistants working with this codebase

## Table of Contents

1. [Repository Overview](#repository-overview)
2. [Project Structure](#project-structure)
3. [Development Setup](#development-setup)
4. [Development Workflows](#development-workflows)
5. [Coding Conventions](#coding-conventions)
6. [Testing Strategy](#testing-strategy)
7. [Deployment Process](#deployment-process)
8. [Common Tasks](#common-tasks)
9. [Troubleshooting](#troubleshooting)
10. [AI Assistant Guidelines](#ai-assistant-guidelines)

---

## Repository Overview

### Purpose
This repository contains the Cloud infrastructure and/or application codebase for emme3dtech.

**Note:** This is a new repository. This section should be updated with:
- Primary purpose and business objectives
- Target users or systems
- Key technologies and frameworks
- Integration points with other systems

### Technology Stack
*To be documented as the project evolves*

Typical cloud project technologies may include:
- **Infrastructure:** Terraform, CloudFormation, Pulumi
- **Container Orchestration:** Kubernetes, Docker, ECS
- **Cloud Providers:** AWS, Azure, GCP
- **CI/CD:** GitHub Actions, GitLab CI, Jenkins
- **Monitoring:** Prometheus, Grafana, CloudWatch
- **Languages:** Python, Go, Node.js, Java

---

## Project Structure

### Recommended Directory Layout

```
/
├── .github/              # GitHub-specific configurations
│   └── workflows/        # GitHub Actions CI/CD workflows
├── docs/                 # Documentation
│   ├── architecture/     # Architecture diagrams and decisions
│   ├── api/              # API documentation
│   └── guides/           # Developer and operational guides
├── infrastructure/       # Infrastructure as Code
│   ├── terraform/        # Terraform configurations
│   ├── kubernetes/       # K8s manifests
│   └── helm/             # Helm charts
├── services/             # Microservices or application code
│   ├── service-a/
│   ├── service-b/
│   └── shared/           # Shared libraries and utilities
├── scripts/              # Automation and utility scripts
│   ├── setup/            # Environment setup scripts
│   ├── deploy/           # Deployment scripts
│   └── utils/            # Utility scripts
├── tests/                # Test suites
│   ├── integration/      # Integration tests
│   ├── e2e/              # End-to-end tests
│   └── load/             # Load and performance tests
├── config/               # Configuration files
│   ├── dev/              # Development environment
│   ├── staging/          # Staging environment
│   └── production/       # Production environment
├── .gitignore
├── README.md             # User-facing documentation
├── CLAUDE.md             # This file - AI assistant guide
└── CONTRIBUTING.md       # Contribution guidelines
```

### Key Directories
*Update this section as the project structure is established*

---

## Development Setup

### Prerequisites
*To be documented. Common prerequisites include:*
- Git
- Docker and Docker Compose
- Cloud CLI tools (aws-cli, gcloud, az)
- Language-specific tools (Node.js, Python, Go, etc.)
- Kubernetes CLI (kubectl)
- Infrastructure tools (terraform, helm)

### Initial Setup

```bash
# Clone the repository
git clone <repository-url>
cd Cloud

# Set up environment
# (Add specific setup commands here)

# Install dependencies
# (Add dependency installation commands)

# Configure local environment
# (Add configuration steps)

# Verify setup
# (Add verification commands)
```

### Environment Variables
*Document required environment variables:*

```bash
# Example format
export CLOUD_PROVIDER="aws"
export ENVIRONMENT="development"
export REGION="us-east-1"
# Add specific variables as needed
```

---

## Development Workflows

### Branch Strategy

**Branch Naming Convention:**
- `main` or `master` - Production-ready code
- `develop` - Integration branch for features
- `feature/<name>` - New features
- `bugfix/<name>` - Bug fixes
- `hotfix/<name>` - Urgent production fixes
- `release/<version>` - Release preparation
- `claude/<session-id>` - AI assistant branches (auto-generated)

### Git Workflow

1. **Create Feature Branch**
   ```bash
   git checkout -b feature/my-new-feature
   ```

2. **Make Changes and Commit**
   ```bash
   git add .
   git commit -m "feat: add new cloud deployment configuration"
   ```

3. **Keep Branch Updated**
   ```bash
   git fetch origin
   git rebase origin/main
   ```

4. **Push Changes**
   ```bash
   git push -u origin feature/my-new-feature
   ```

5. **Create Pull Request**
   - Provide clear description
   - Reference related issues
   - Request reviews from relevant team members

### Commit Message Convention

Follow [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <subject>

<body>

<footer>
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `perf`: Performance improvements
- `test`: Test additions or changes
- `chore`: Build process or auxiliary tool changes
- `ci`: CI/CD changes

**Examples:**
```
feat(infrastructure): add Terraform module for S3 bucket management
fix(api): resolve timeout issue in health check endpoint
docs(readme): update deployment instructions
```

---

## Coding Conventions

### General Principles

1. **Code Quality**
   - Write self-documenting code with clear variable/function names
   - Keep functions small and focused (single responsibility)
   - Avoid deep nesting (max 3-4 levels)
   - Comment complex logic, not obvious code

2. **Security Best Practices**
   - Never commit secrets, API keys, or credentials
   - Use environment variables or secret management systems
   - Validate all inputs
   - Follow principle of least privilege
   - Keep dependencies updated

3. **Error Handling**
   - Handle errors explicitly
   - Provide meaningful error messages
   - Log errors with appropriate context
   - Use proper error types/classes

4. **Documentation**
   - Document public APIs and interfaces
   - Include usage examples
   - Keep documentation in sync with code
   - Use inline comments for complex logic

### Language-Specific Guidelines

#### Python
```python
# Follow PEP 8 style guide
# Use type hints
# Use docstrings for functions and classes

def deploy_service(service_name: str, environment: str) -> bool:
    """
    Deploy a service to the specified environment.

    Args:
        service_name: Name of the service to deploy
        environment: Target environment (dev, staging, prod)

    Returns:
        True if deployment successful, False otherwise
    """
    pass
```

#### JavaScript/TypeScript
```javascript
// Use modern ES6+ syntax
// Prefer const over let, avoid var
// Use async/await over callbacks
// Add JSDoc comments for complex functions

/**
 * Deploy service to cloud environment
 * @param {string} serviceName - Service identifier
 * @param {string} environment - Target environment
 * @returns {Promise<boolean>} Deployment success status
 */
async function deployService(serviceName, environment) {
    // Implementation
}
```

#### Infrastructure as Code (Terraform)
```hcl
# Use meaningful resource names
# Add descriptions to variables
# Use modules for reusable components
# Tag all resources appropriately

variable "environment" {
  description = "Deployment environment (dev, staging, prod)"
  type        = string
  validation {
    condition     = contains(["dev", "staging", "prod"], var.environment)
    error_message = "Environment must be dev, staging, or prod."
  }
}
```

---

## Testing Strategy

### Test Levels

1. **Unit Tests**
   - Test individual functions/methods
   - Mock external dependencies
   - Aim for >80% code coverage

2. **Integration Tests**
   - Test component interactions
   - Use test databases/services
   - Verify API contracts

3. **End-to-End Tests**
   - Test complete user workflows
   - Use staging environment
   - Automate critical paths

4. **Infrastructure Tests**
   - Validate Terraform/CloudFormation
   - Test configuration management
   - Verify security policies

### Running Tests

```bash
# Run all tests
# (Add specific test commands)

# Run unit tests
# (Add unit test commands)

# Run integration tests
# (Add integration test commands)

# Run with coverage
# (Add coverage commands)
```

### Test Organization
*Document test organization patterns as they're established*

---

## Deployment Process

### Environments

1. **Development**
   - Automatic deployment from `develop` branch
   - Continuous integration testing
   - Rapid iteration environment

2. **Staging**
   - Deployment from `release/*` branches
   - Pre-production testing
   - Performance and load testing

3. **Production**
   - Deployment from `main` branch
   - Requires approval
   - Automated rollback on failure

### Deployment Steps

```bash
# 1. Pre-deployment checks
# (Add pre-deployment validation)

# 2. Deploy infrastructure
# (Add infrastructure deployment commands)

# 3. Deploy applications
# (Add application deployment commands)

# 4. Post-deployment verification
# (Add verification steps)

# 5. Smoke tests
# (Add smoke test commands)
```

### Rollback Procedure

```bash
# Emergency rollback
# (Add rollback commands)
```

---

## Common Tasks

### Infrastructure Management

```bash
# Initialize Terraform
# terraform init

# Plan infrastructure changes
# terraform plan -var-file=config/dev.tfvars

# Apply infrastructure changes
# terraform apply -var-file=config/dev.tfvars

# Destroy infrastructure
# terraform destroy -var-file=config/dev.tfvars
```

### Container Operations

```bash
# Build Docker image
# docker build -t service-name:tag .

# Run locally
# docker-compose up -d

# View logs
# docker-compose logs -f service-name

# Stop services
# docker-compose down
```

### Kubernetes Operations

```bash
# Apply manifests
# kubectl apply -f kubernetes/

# Check pod status
# kubectl get pods -n namespace

# View logs
# kubectl logs -f pod-name -n namespace

# Port forward for local access
# kubectl port-forward service/service-name 8080:80 -n namespace
```

### Database Operations

```bash
# Run migrations
# (Add migration commands)

# Backup database
# (Add backup commands)

# Restore database
# (Add restore commands)
```

---

## Troubleshooting

### Common Issues

#### Issue: Environment not starting
**Symptoms:** Services fail to start or crash
**Solutions:**
1. Check logs for error messages
2. Verify environment variables are set
3. Ensure dependencies are installed
4. Check port conflicts

#### Issue: Deployment failures
**Symptoms:** Deployment pipeline fails
**Solutions:**
1. Review CI/CD logs
2. Verify credentials and permissions
3. Check resource quotas
4. Validate configuration files

#### Issue: Performance problems
**Symptoms:** Slow response times, timeouts
**Solutions:**
1. Check resource utilization (CPU, memory)
2. Review application logs for bottlenecks
3. Verify database query performance
4. Check network connectivity

### Debugging Tools

```bash
# View system logs
# journalctl -u service-name -f

# Check resource usage
# top or htop

# Network debugging
# netstat -tulpn
# tcpdump -i any port 8080

# Cloud-specific debugging
# (Add cloud provider CLI debugging commands)
```

---

## AI Assistant Guidelines

### When Working on This Repository

1. **Always Read Before Writing**
   - Use Read tool to examine existing files
   - Understand current patterns and conventions
   - Maintain consistency with existing code

2. **Search Thoroughly**
   - Use Grep to find similar implementations
   - Check for existing utilities before creating new ones
   - Look for configuration files and constants

3. **Follow Established Patterns**
   - Match existing code style
   - Use established error handling patterns
   - Follow naming conventions
   - Reuse existing components and utilities

4. **Security First**
   - Never commit secrets or credentials
   - Validate all inputs
   - Follow OWASP best practices
   - Use parameterized queries for databases
   - Implement proper authentication and authorization

5. **Testing Requirements**
   - Write tests for new features
   - Update tests when modifying code
   - Ensure tests pass before committing
   - Add integration tests for API changes

6. **Documentation**
   - Update this CLAUDE.md as the project evolves
   - Add inline comments for complex logic
   - Update API documentation
   - Document configuration changes

7. **Git Operations**
   - Create descriptive commit messages
   - Work on feature branches
   - Keep commits atomic and focused
   - Rebase before pushing to keep history clean

8. **Communication**
   - Ask clarifying questions when requirements are unclear
   - Explain significant architectural decisions
   - Document assumptions
   - Highlight potential risks or trade-offs

### Code Review Checklist

Before completing a task, verify:

- [ ] Code follows established conventions
- [ ] Tests are written and passing
- [ ] Documentation is updated
- [ ] No secrets or credentials in code
- [ ] Error handling is implemented
- [ ] Edge cases are considered
- [ ] Performance implications are understood
- [ ] Security best practices are followed
- [ ] Changes are backwards compatible (if applicable)
- [ ] Commit messages are clear and descriptive

### Common Patterns to Follow

#### Error Handling Pattern
```python
# Example pattern - update with actual project patterns
try:
    result = perform_operation()
    logger.info(f"Operation completed successfully: {result}")
    return result
except SpecificException as e:
    logger.error(f"Operation failed: {str(e)}", exc_info=True)
    raise
finally:
    cleanup_resources()
```

#### Configuration Loading Pattern
```python
# Example pattern - update with actual project patterns
def load_config(environment: str) -> dict:
    """Load configuration for specified environment."""
    config_path = f"config/{environment}.yaml"
    with open(config_path, 'r') as f:
        return yaml.safe_load(f)
```

#### Logging Pattern
```python
# Example pattern - update with actual project patterns
import logging

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

logger.info("Informational message")
logger.warning("Warning message")
logger.error("Error message", exc_info=True)
```

---

## Maintenance Notes

### Keeping This Document Updated

This CLAUDE.md should be updated when:
- Project structure changes significantly
- New development patterns are established
- Dependencies or tools are added/changed
- Deployment process is modified
- New coding conventions are adopted
- Common issues and solutions are identified

### Document Sections to Expand

As the project evolves, prioritize documenting:
1. ✅ Actual technology stack and dependencies
2. ✅ Real project structure and directory purposes
3. ✅ Environment-specific configurations
4. ✅ API endpoints and interfaces
5. ✅ Database schemas and migrations
6. ✅ Third-party integrations
7. ✅ Monitoring and alerting setup
8. ✅ Disaster recovery procedures
9. ✅ Performance optimization techniques
10. ✅ Security policies and compliance requirements

---

## Quick Reference

### Essential Commands
```bash
# Setup
git clone <repository-url>
cd Cloud

# Development
# (Add common development commands)

# Testing
# (Add test commands)

# Deployment
# (Add deployment commands)
```

### Important Links
- Repository: http://local_proxy@127.0.0.1:26935/git/emme3dtech-hash/Cloud
- CI/CD: *(Add link when configured)*
- Monitoring: *(Add link when configured)*
- Documentation: *(Add link when created)*

### Key Contacts
- Team Lead: *(To be added)*
- DevOps: *(To be added)*
- Security: *(To be added)*

---

## Version History

| Date | Version | Changes | Author |
|------|---------|---------|--------|
| 2025-11-14 | 1.0.0 | Initial CLAUDE.md creation | AI Assistant |

---

**Note to Future AI Assistants:** This document is your primary guide for understanding and working with this repository. Always read this file when starting a new session, and keep it updated as the project evolves. When in doubt, ask questions and maintain consistency with existing code patterns.
