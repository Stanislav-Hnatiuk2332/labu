from routers.guide import router as guide_router
from routers.server import router as server_router
from routers.start import router as start_router
from routers.support import router as support_router

# Порядок важливий: специфічні роутери йдуть першими, support_router (із fallback) — останнім
all_routers = [
    start_router,
    server_router,
    guide_router,
    support_router,
]
