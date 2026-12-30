"""Convert shot cards into a portable editing timeline."""

from collections.abc import Callable, Iterable
from dataclasses import dataclass


@dataclass(frozen=True)
class Shot:
    name: str
    frames: int
    action: str
    start_image: str
    end_image: str = ""


@dataclass(frozen=True)
class Clip:
    shot: Shot
    start: int
    stop: int


def timeline(shots: Iterable[Shot]) -> list[Clip]:
    seen = set()
    clips = []
    offset = 0
    for shot in shots:
        if not shot.name.strip() or shot.name in seen:
            raise ValueError("镜号为空或重复")
        if type(shot.frames) is not int or shot.frames <= 0:
            raise ValueError("帧数应为正整数")
        if not shot.start_image.strip() or not shot.action.strip():
            raise ValueError("缺少首帧或动作说明")
        seen.add(shot.name)
        clips.append(Clip(shot, offset, offset + shot.frames))
        offset += shot.frames
    return clips


def build(shots: Iterable[Shot], adapter: Callable[[Clip], str]) -> list[str]:
    """Validate the entire sequence before handing clips to an adapter."""
    return [adapter(clip) for clip in timeline(shots)]
