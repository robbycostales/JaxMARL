from .multi_agent_env import MultiAgentEnv, State
from .spaces import Space, Discrete, Box, MultiDiscrete, Dict, Tuple

# Core environments - always available
from .jaxnav import JaxNav

# Optional imports - skip if dependencies not available
try:
    from .mpe import (
        SimpleMPE,
        SimpleTagMPE,
        SimpleWorldCommMPE,
        SimpleSpreadMPE,
        SimpleCryptoMPE,
        SimpleSpeakerListenerMPE,
        SimplePushMPE,
        SimpleAdversaryMPE,
        SimpleReferenceMPE,
        SimpleFacmacMPE,
        SimpleFacmacMPE3a,
        SimpleFacmacMPE6a,
        SimpleFacmacMPE9a,
    )
except ImportError:
    pass

try:
    from .smax import SMAX, HeuristicEnemySMAX, LearnedPolicyEnemySMAX
except ImportError:
    pass

try:
    from .switch_riddle import SwitchRiddle
except ImportError:
    pass

try:
    from .overcooked import Overcooked, overcooked_layouts
    from .overcooked_v2 import OvercookedV2, overcooked_v2_layouts
except ImportError:
    pass

try:
    from .mabrax import Ant, Humanoid, Hopper, Walker2d, HalfCheetah
except ImportError:
    pass

try:
    from .hanabi import Hanabi
except ImportError:
    pass

try:
    from .storm import InTheGrid, InTheGrid_2p, InTheMatrix
except ImportError:
    pass

try:
    from .coin_game import CoinGame
except ImportError:
    pass
