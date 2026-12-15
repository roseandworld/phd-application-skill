# 面试 / proposal 配图 prompt

用法：每个 prompt 前面拼上"统一风格"，保证一组图风格一致。生图模型写字容易错，图上文字越少越好，标签在 PPT 里用原生文本框加。

## 统一风格（拼在每个 prompt 前）

Clean flat vector scientific illustration for an academic research presentation, 16:9, pure white background, generous whitespace, thin dark-gray outlines, soft rounded shapes, consistent limited palette: <color 1 hex> for <concept 1>, <color 2 hex> for <concept 2>, <color 3 hex> for <concept 3>, light gray (#E5E7EB) for containers and panels. Minimalist figures without facial detail, no photorealism, no 3D rendering, no gradients, no drop shadows, no decorative clutter. Text labels short, sans-serif, large, and spelled exactly as given; if unsure, leave a blank rounded label box instead of text.

## 常用图型

### 1. 动机图（三格漫画）
A three-panel horizontal comic strip showing <a concrete everyday moment that reveals the problem>, read left to right. Panel 1: … Panel 2: … Panel 3: … Labels: "<label 1>", "<label 2>". Nothing else written.

### 2. 定位图（现有方法缺哪一块）
A left-to-right pipeline diagram comparing how existing systems get their input. Left: a stack of gray cards labeled "<existing input 1>", "<existing input 2>", "<existing input 3>" feeding thin gray arrows into a central box "<core question>". Below, a highlighted card "<your input (ours)>" feeds the same box with a thick colored arrow. The center box feeds "<downstream task>", which outputs "<result>".

### 3. 方法总览（三阶段）
A clean method overview diagram, left to right, three stages. Stage 1: <input and module>. Stage 2: <intermediate representation>. Stage 3: <two branches or outputs> merging into "<final output>".

### 4. 架构图
An architecture diagram arranged in <N> horizontal bands. Top band: <…>. Middle band: <…>. Bottom band: <…>, with arrows showing which band feeds which.

### 5. 五年路线图
A horizontal roadmap with five milestones along a gently rising path, each a rounded card with a simple icon and a year tag: Year 1 "<title>", Year 2 "<title>", Year 3 "<title>", Year 4 "<title>", Year 5 "Thesis". A bracket over Years 1–2 labeled "This proposal"; a faint baseline band labeled "Foundation: <your prior work>".

### 6. 和老师组的连接
A two-column bridge diagram. Left column gray cards titled "<Lab name>": "<their direction 1>", "<2>", "<3>". Right column colored cards titled "My work": "<your direction 1>", "<2>", "<3>". Thin arrows pair them row by row. Minimal text.
