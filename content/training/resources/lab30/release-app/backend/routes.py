"""Kiro Crew adapter. Not installed or enabled by the course builder."""
from pathlib import Path
from aiohttp import web
from dataclasses import dataclass
from typing import Callable

@dataclass
class Route:
    method: str
    path: str
    handler: Callable
from .service import preview,create_draft,Conflict

async def preview_route(request,ctx):
    try:return web.json_response(preview(await request.json()))
    except (ValueError,TypeError) as e:return web.json_response({'state':'error','error':str(e)},status=400)

async def draft_route(request,ctx):
    try:return web.json_response(create_draft(await request.json(),Path(ctx.data_dir)/'drafts'))
    except Conflict as e:return web.json_response({'state':'conflict','error':str(e)},status=409)
    except (ValueError,TypeError) as e:return web.json_response({'state':'error','error':str(e)},status=400)

def register_routes(ctx):
    return [Route('POST','/preview',preview_route),Route('POST','/draft',draft_route)]
