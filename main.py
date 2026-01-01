#An Ultimate Calculator made with Python
'''
Program Name: The Ultimate Calculator by Aoishik(@aoi2010)
Description: Ultimate Calculator is a powerful, extensible math cli application with unique power and extensive expandability, intended
    to become a great aid to more than to mere arithmetic.
    It is capable of manipulation of algebraic equations like simplify, expand, factor expressions, solving equations, factoring, and standard calculator functions.
    The project will be students and makers friendly.
    This goal is to make advanced mathematics accesible, intuitive, and interactive, turning complex problems into something you can explore.
'''
#This is a menu driven program

# Importing necessary libraries including a math library for algebraic equations and factorization
import math
import sympy as sp

# Some special signs
mul: str = "×" # Python:* Special:×
div: str = "÷" #Python:/ Special:÷

# Normal Calculator
def n_calc(exp: str) -> float:
    opl: list = ["(",")","+","-","*","/","**","%","//"] #This is the list of arithmetic operators currently supported
    spl: list = ["[","]","{","}","X","x","×","÷","^"] #This is the list of special characters to be replaced
    #Checkin