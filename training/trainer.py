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
# trainer MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
from utils.validators import (
    validate_same_length,
    validate_non_empty,
)


# --------------------------------------------------
# trainer
# --------------------------------------------------
class Trainer:
    def __init__(self, model, loss, optimizer):
        self.model = model
        self.loss = loss
        self.optimizer = optimizer
    
    def train(self, X, y, epochs=100):
        validate_non_empty(X, 'X')
        validate_non_empty(y, 'y')
        validate_same_length(X, y)

        for _ in range(epochs):
            preds = self.model.forward(X)

            # use loss
            loss_value = self.loss.loss(preds, y)

            # Proper separation of concerns
            grad_loss = self.loss.gradient(preds, y)
            grad_params = self.model.gradients(X, grad_loss)

            self.optimizer.step(self.model.weights,
                                grad_params)
