# State Diagram — Approval Workflow (Lab 7)

```text
          +---------+
          |  draft  |
          +---------+
               |
       action_submit()  [Equipment User / Manager]
               v
        +-------------+
        |  submitted  |
        +-------------+
         /           \
action_approve()   action_reject()
[Manager only]     [Manager only]
       /               \
      v                 v
+----------+       +----------+
| approved |       | rejected |
+----------+       +----------+
```
