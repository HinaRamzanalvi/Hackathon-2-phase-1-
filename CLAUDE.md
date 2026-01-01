# Claude Code Instructions

This document provides guidance on how to continue developing the Todo application using Claude Code and Spec-Kit Plus.

## Overview

This project uses a spec-driven development approach where all code is generated from specifications using Claude Code. No manual coding is performed - all implementation is AI-generated based on detailed Markdown specifications.

## Project Structure

- `/specs-history/` - Contains all feature specifications in Markdown format
- `/src/` - Contains all generated Python source code
- `/contracts/` - Contains API contracts and interface definitions
- `Constitution.md` - Project principles and constraints
- `PLAN.md` - Project plan and timeline
- `CLAUDE.md` - This file (instructions for Claude Code usage)

## Development Workflow

### 1. Adding New Features
1. Create or update a specification in `/specs-history/`
2. Review and refine the specification until it's complete
3. Use Claude Code to generate the implementation based on the spec
4. Test the generated code
5. Iterate if needed by refining the specification

### 2. Fixing Issues
1. Identify the issue and update the relevant specification
2. Use Claude Code to regenerate the affected code
3. Test the fix

### 3. Refactoring
1. Update the specification to reflect the desired changes
2. Use Claude Code to implement the refactored design

## Claude Code Commands

### Specification Creation
- `/sp.specify` - Create a new feature specification
- `/sp.clarify` - Clarify ambiguous requirements in a specification
- `/sp.plan` - Generate project plan from specification
- `/sp.tasks` - Generate implementation tasks from specification

### Implementation
- `/sp.implement` - Generate code based on tasks
- `/sp.analyze` - Analyze consistency between artifacts
- `/sp.adr` - Create architecture decision record

### Project Management
- `/sp.constitution` - Review project constitution
- `/sp.checklist` - Generate quality checklist
- `/sp.phr` - Create prompt history record

## Best Practices

1. **Specification Quality**: Write clear, unambiguous, and testable specifications
2. **Incremental Development**: Make small, focused changes
3. **Review Before Generation**: Verify specifications before generating code
4. **Test Generated Code**: Always validate that generated code meets requirements
5. **Document Decisions**: Use ADRs for significant architectural decisions

## Constraints

- No manual code editing - all code must be AI-generated
- Follow the project constitution strictly
- Use only standard Python libraries (no third-party dependencies in Phase I)
- Maintain in-memory only storage for Phase I
- Console-only interface for Phase I

## Getting Started

1. Review the existing specification in `specs-history/spec-v1.md`
2. Create a new feature specification if you want to add functionality
3. Use the appropriate Claude Code commands to generate implementation
4. Follow the spec-driven development workflow