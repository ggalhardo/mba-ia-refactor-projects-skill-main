# Reference: Audit Report Template

```markdown
================================
ARCHITECTURE AUDIT REPORT
================================
Project: {project_name}
Stack:   {stack}
Files:   {file_count} analyzed | ~{line_count} lines of code

## Summary
CRITICAL: {c_count} | HIGH: {h_count} | MEDIUM: {m_count} | LOW: {l_count}

## Findings

### [{severity}] {title}
File: {file}:{line}
Description: {description}
Impact: {impact}
Recommendation: {recommendation}

================================
Total: {total} findings
================================

Phase 2 complete. Proceed with refactoring (Phase 3)? [y/n]
> 
```
