# --------------------------------------------------
# -*- Python -*- Compatibility Header
#
# Copyright (C) 2023 Developer Jarvis (Pen Name)
#
# This file is part of the Log Pattern Detection Tool Library. This library is free
# software; you can redistribute it and/or modify it under the
# terms of the GNU General Public License as published by the
# Free Software Foundation; either version 3, or (at your option)
# any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program. If not, see <https://www.gnu.org/licenses/>.
#
# SPDX-License-Identifier: GPL-3.0-or-later
#
# Machine Learning Pipeline (No Frameworks) - Implement regression and classification manually
# Skills: math, optimization, algorithms
#
# Author: Developer Jarvis (Pen Name)
# Contact: https://github.com/DeveloperJarvis
#
# --------------------------------------------------

# --------------------------------------------------
# test_logistic_gradients MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import math
from models.classification.logistic_regression import LogisticRegression


def numerical_grad(model, X, y, eps=1e-5):
    grads = []
    for i in range(len(model.weights)):
        orig = model.weights[i]
        model.weights[i] = orig + eps
        l1 = model.loss(X, y)
        model.weights[i] = orig - eps
        l2 = model.loss(X, y)
        grads.append((l1 -l2) / (2 * eps))
        model.weights[i] = orig
    return grads


def test_logistic_gradient_close():
    X = [[1, 0], [1, 1]]
    y = [0, 1]

    model = LogisticRegression(weights=[0.1, -0.2])
    analytic = model.gradients(X, y)
    numeric = numerical_grad(model, X, y)

    for a, n in zip(analytic, numeric):
        assert math.isclose(a, n, rel_tol=1e-4)
