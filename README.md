# Calculator — Python OOP

>⭐ If you like this project, consider giving it a star — it really helps and motivates me to build more!

A desktop calculator built with Python using Object-Oriented Programming principles.

## 📌 Project Description

This is a **fully functional calculator** built with Python's Tkinter library. It supports basic arithmetic operations with a clean, modern interface. The project demonstrates advanced OOP concepts including **Abstraction**, **Inheritance**, **Encapsulation**, and **Polymorphism**.

##✨ Features
- GUI interface using Tkinter (no installation needed)
- OOP design — abstract base class with 5 operation subclasses
- Supports: Addition, Subtraction, Multiplication, Division, Modulus
- Real-time expression display (e.g. `2 + 5 =`)
- Keyboard support

## Tech Stack
- Python 3
- Tkinter (built-in)
- OOP — Abstract Classes, Inheritance, Polymorphism

## 📚 Concepts Used

| Concept | Implementation |
|---------|---------------|
| 🏗️ **Abstraction** | `Operation` abstract base class |
| 📦 **Inheritance** | `Addition`, `Subtraction`, etc. inherit from `Operation` |
| 🔒 **Encapsulation** | Private attributes with getter/setter methods |
| 🔄 **Polymorphism** | Each operation has its own `calculate()` method |
| 🎨 **GUI Development** | Tkinter for interface |
| ⌨️ **Event Handling** | Button clicks and keyboard shortcuts |
| 🧠 **Error Handling** | Division by zero, modulus by zero |

## How to Run
```bash
python "Calculator using OOP in Python.py"
```

## OOP Structure
- `Operation` — Abstract base class
- `Addition`, `Subtraction`, `Multiplication`, `Division`, `Modulus` — Subclasses
- `CalculatorApp` — GUI layer (Tkinter)

## Originally written in C++, translated to Python

## Preview
![Calculator](screenshot.png)
