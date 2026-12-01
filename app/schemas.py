from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


class RobotTask(BaseModel):
    model_config = ConfigDict(extra="forbid")

    action: Literal["move", "rotate", "stop"]
    direction: Literal["forward", "backward", "left", "right"] | None = None
    distance: float | None = Field(default=None, ge=0, le=1.0)
    angle: float | None = Field(default=None, ge=0, le=180)

    @model_validator(mode="after")
    def validate_action_parameters(self):
        if self.action == "move":
            if self.direction not in ("forward", "backward") or self.distance is None or self.angle is not None:
                raise ValueError("move requires a forward/backward direction and distance only")
        elif self.action == "rotate":
            if self.direction not in ("left", "right") or self.angle is None or self.distance is not None:
                raise ValueError("rotate requires a left/right direction and angle only")
        elif any(value is not None for value in (self.direction, self.distance, self.angle)):
            raise ValueError("stop does not accept additional parameters")
        return self


class TaskPlan(BaseModel):
    task: list[RobotTask] = Field(max_length=5)
