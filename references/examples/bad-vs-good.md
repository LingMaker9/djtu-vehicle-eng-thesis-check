# Common Mistakes and Corrections

A quick reference of frequent formatting errors found in DJTU thesis submissions,
with corrected versions. Used as training material — not loaded by scripts.

---

## 1. Wrong citation format

**Bad** (author-year — not acceptable):
```
The bogie frame was modelled using a shell element approach (Zhang et al., 2021).
```

**Good** (numbered):
```
The bogie frame was modelled using a shell element approach [1].
```

---

## 2. Abbreviation not introduced on first use

**Bad:**
```
The FEM model consists of 500 000 elements.
```

**Good:**
```
The Finite Element Method (FEM) model consists of 500 000 elements.
```

---

## 3. Missing figure caption

**Bad:**
```
![stress_plot.png]
The figure above shows the von Mises stress distribution.
```

**Good:**
```
![stress_plot.png]
**Figure 4.2** — Von Mises stress distribution under load case 1; peak value 287 MPa.
```

---

## 4. Heading depth too deep

**Bad** (H4 is not allowed):
```
#### 3.2.1.1 Sub-sub-subsection
```

**Good** — restructure to stay within H3:
```
### 3.2.1 Relevant Subsection
```
Incorporate the extra level of detail into prose rather than a heading.

---

## 5. Table caption below the table

**Bad:**
```
| A | B |
|---|---|
| 1 | 2 |
**Table 3.1** — This is below the table, which is wrong.
```

**Good** (caption above the table):
```
**Table 3.1** — Description of the data.

| A | B |
|---|---|
| 1 | 2 |
```

---

## 6. Section out of order

**Bad** — Conclusion placed before Discussion:
```
## Conclusion
## Discussion
```

**Good:**
```
## Discussion
## Conclusion
```

---

## 7. References section missing

Every thesis must end with:
```
## References

[1] Author. Title. *Journal*, Year, Vol(Issue): pages.
```
