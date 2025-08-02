# P-y-tems: Hybris Data Model Visualizer

[![Python](https://img.shields.io/badge/Python-2.7-blue.svg)](https://python.org)
[![NetworkX](https://img.shields.io/badge/NetworkX-1.10-green.svg)](https://networkx.org)
[![Status](https://img.shields.io/badge/Status-Experimental-orange.svg)]()

A Python tool that transforms complex Hybris e-commerce data models into intuitive network graph visualizations. When you inherit a data model designed by "a bunch of other people" and need to understand what's actually in it, this tool creates clear visual representations with color-coded health indicators.

## 🎯 What it does

**Problem**: Hybris items.xml files contain complex data relationships that are difficult to understand through code alone.

**Solution**: Generates interactive network graphs that:
- 🔴 **Red nodes**: Item types with rule violations (needs attention)
- 🟢 **Green nodes**: Clean, compliant item types  
- 📊 **Relationship mapping**: Visual connections between data entities
- 📈 **Analytics reports**: Node degree analysis and compliance metrics

Perfect for data architects, developers, and consultants working with large Hybris implementations.

## 🚀 Quick Start

### Prerequisites
- Python 2.7 with virtualenv and pip
- Access to Hybris items.xml files and compliance reports

### Installation

1. **Setup virtual environment**
   ```bash
   source env/bin/activate
   pip install -r requirements.txt
   ```

2. **Configure data sources** 
   Edit `src/config.py` with your paths:
   ```python
   HYBRIS_CUSTOM_ROOT = '/path/to/hybris/custom'
   ITEMS_XML_PATHS = ['/module/resources/items.xml', ...]
   HYBRIS_REPORT_XLSX_FILE = '/path/to/compliance-report.xlsx'
   ```

3. **Generate graphs**
   ```bash
   cd src && python pytems.py
   ```

### XML Schema Binding (Optional)
If you need to regenerate the PyXB binding:
```bash
cd src
pyxbgen -u /path/to/items.xsd -m yitems
``` 


## 📊 Technical Architecture

**Core Components:**
- **PyXB XML Binding**: Auto-generated schema bindings for type-safe XML processing
- **NetworkX Graph Engine**: Directed graph modeling of data relationships  
- **Matplotlib Visualization**: Large-format (50x50) network diagrams
- **Excel Integration**: Compliance report parsing and analytics output

**Data Flow:**
XML Files → PyXB Binding → NetworkX Graph → Matplotlib Visualization + Excel Reports

## 🔮 Future Enhancements

This experimental project has room for exciting improvements:

- **🔶 Multi-level compliance**: Green/yellow/orange/red severity indicators
- **📊 Database integration**: Live data volume queries for each item type  
- **🌐 Web interface**: Interactive HTML dashboards with linked diagrams
- **📈 GraphViz export**: Version-controllable .dot files for CI/CD pipelines
- **⚙️ Optional reporting**: Make compliance reports optional for pure schema visualization

## 🤝 Connect

Questions or collaboration ideas? Reach out via [Bitbucket](https://bitbucket.org/noelnv)

*Response time: 6-8 weeks (this is a side project!)*