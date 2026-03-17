---
name: draw-io
description: draw.io diagram creation, editing, and PNG conversion with consistent fonts, layout, and AWS icon usage.
---

# draw.io Diagram Skill

## 1. Basic Rules
- Edit only `.drawio` files, never `.drawio.png` directly
- Output only valid mxGraphModel XML
- Always include id="0" and id="1" as base cells
- Use transparent background: page="0" not background="#ffffff"

## 2. XML Structure Template
```xml
<mxGraphModel page="0" defaultFontFamily="Helvetica">
  <root>
    <mxCell id="0"/>
    <mxCell id="1" parent="0"/>

    <!-- ARROWS FIRST (back layer) -->
    <mxCell id="a1" style="edgeStyle=orthogonalEdgeStyle;rounded=0;" 
            edge="1" source="2" target="3" parent="1">
      <mxGeometry relative="1" as="geometry"/>
    </mxCell>

    <!-- BOXES SECOND (front layer) -->
    <mxCell id="2" value="Box A" 
            style="rounded=1;whiteSpace=wrap;fillColor=#dae8fc;strokeColor=#6c8ebf;fontSize=14;" 
            vertex="1" parent="1">
      <mxGeometry x="100" y="100" width="120" height="60" as="geometry"/>
    </mxCell>
    <mxCell id="3" value="Box B" 
            style="rounded=1;whiteSpace=wrap;fillColor=#d5e8d4;strokeColor=#82b366;fontSize=14;" 
            vertex="1" parent="1">
      <mxGeometry x="300" y="100" width="120" height="60" as="geometry"/>
    </mxCell>
  </root>
</mxGraphModel>
```

## 3. Shape Styles
- Rectangle:  `rounded=1;whiteSpace=wrap;fillColor=#dae8fc;strokeColor=#6c8ebf;fontSize=14;`
- Diamond:    `rhombus;whiteSpace=wrap;fillColor=#fff2cc;strokeColor=#d6b656;fontSize=14;`
- Circle:     `ellipse;whiteSpace=wrap;fillColor=#d5e8d4;strokeColor=#82b366;fontSize=14;`
- Container:  `swimlane;fillColor=#f5f5f5;strokeColor=#666;fontSize=14;fontStyle=1;`
- Arrow:      `edgeStyle=orthogonalEdgeStyle;rounded=0;fontSize=12;`
- AWS Icon:   `shape=mxgraph.aws4.resourceIcon;resIcon=mxgraph.aws4.ec2;`

## 4. Layout Rules
- Arrows MUST be declared BEFORE boxes in XML
- Minimum 30px margin inside any container/frame
- Minimum 60px gap between boxes
- Minimum 20px gap between arrow ends and labels
- Element center = y + (height / 2)

## 5. Design Principles
- Label ALL elements clearly
- Use colors to group related elements (blue=input, green=process, yellow=decision, red=output)
- Use 2 unidirectional arrows instead of 1 bidirectional
- Add edge labels for important connections
- Font size 14px minimum for readability

## 6. Arrow Connection (explicit coordinates for text labels)
```xml
<mxCell id="a1" style="edgeStyle=orthogonalEdgeStyle;" edge="1" parent="1">
  <mxGeometry relative="1" as="geometry">
    <mxPoint x="200" y="130" as="sourcePoint"/>
    <mxPoint x="300" y="130" as="targetPoint"/>
  </mxGeometry>
</mxCell>
```

## 7. Background Frame with Internal Elements
```xml
<!-- Frame -->
<mxCell id="f1" value="System" style="swimlane;fillColor=#f5f5f5;" vertex="1" parent="1">
  <mxGeometry x="50" y="50" width="400" height="300" as="geometry"/>
</mxCell>
<!-- Internal element — must have parent = frame id -->
<mxCell id="b1" value="Service" style="rounded=1;" vertex="1" parent="f1">
  <mxGeometry x="30" y="60" width="120" height="60" as="geometry"/>
</mxCell>
```

## 8. Checklist
- [ ] id="0" and id="1" always present
- [ ] page="0" set (transparent background)
- [ ] Arrows declared BEFORE boxes
- [ ] All boxes: vertex="1" parent="1"
- [ ] All arrows: edge="1" with source and target
- [ ] 30px+ margin inside frames
- [ ] Font size 14px+
- [ ] All elements labeled