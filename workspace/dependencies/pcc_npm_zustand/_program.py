# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zustand._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zustand import _values as _storage
from pcc_js.runtime._support import _Context, _default_context
from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_3 as unit_071eec8ac670
from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_1 as unit_176a4f69985d
from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_4 as unit_2abf66c5db29
from pcc_npm_zustand.units.esm import vanilla_70ac10de88 as unit_42c03ace01dc
from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_d as unit_51912b912434
from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_6 as unit_5e1635a7b8e7
from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_a as unit_856f53a0b353
from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_7 as unit_88a0b801dd28
from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_5 as unit_8b118f05f99e
from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_e as unit_958813c7e5b7
from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_9 as unit_963d89728c4c
from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_8 as unit_b3812b289ee3
from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_0 as unit_d6ab9f6c6ccb
from pcc_js.runtime._program import _initialize as initialize_pcc_js
from pcc_node_runtime.runtime._program import _initialize as initialize_pcc_node_runtime
def _initialize_globals(state):
    with state._heap.frame(state, ()) as _roots:
        pass
        value_1 = _roots.keep(None)
        state.global____npm_cache_packages_087394cbb9aede56c3_bb1289fe47 = _Cell(value_1, True)
        state._global_roots.append(state.global____npm_cache_packages_087394cbb9aede56c3_bb1289fe47)
        value_2 = _roots.keep(None)
        state.global____npm_cache_packages_087394cbb9aede56c3_3f128e60b3 = _Cell(value_2, True)
        state._global_roots.append(state.global____npm_cache_packages_087394cbb9aede56c3_3f128e60b3)
        value_3 = _roots.keep(None)
        state.global____npm_cache_packages_087394cbb9aede56c3_da22df2836 = _Cell(value_3, True)
        state._global_roots.append(state.global____npm_cache_packages_087394cbb9aede56c3_da22df2836)
        value_4 = _roots.keep(None)
        state.global____npm_cache_packages_087394cbb9aede56c3_d6a4cfb39f = _Cell(value_4, True)
        state._global_roots.append(state.global____npm_cache_packages_087394cbb9aede56c3_d6a4cfb39f)
        value_5 = _roots.keep(None)
        state.global____npm_cache_packages_087394cbb9aede56c3_b99ed4dbb6 = _Cell(value_5, True)
        state._global_roots.append(state.global____npm_cache_packages_087394cbb9aede56c3_b99ed4dbb6)
        value_6 = _roots.keep(None)
        state.global____npm_cache_packages_087394cbb9aede56c3_9977c4e5ba = _Cell(value_6, True)
        state._global_roots.append(state.global____npm_cache_packages_087394cbb9aede56c3_9977c4e5ba)
        value_7 = _roots.keep(None)
        state.global____npm_cache_packages_087394cbb9aede56c3_8e4e690c31 = _Cell(value_7, True)
        state._global_roots.append(state.global____npm_cache_packages_087394cbb9aede56c3_8e4e690c31)
        value_8 = _roots.keep(None)
        state.global____npm_cache_packages_087394cbb9aede56c3_4d473bbe2d = _Cell(value_8, True)
        state._global_roots.append(state.global____npm_cache_packages_087394cbb9aede56c3_4d473bbe2d)
        value_9 = _roots.keep(None)
        state.global____npm_cache_packages_087394cbb9aede56c3_8cddb70353 = _Cell(value_9, True)
        state._global_roots.append(state.global____npm_cache_packages_087394cbb9aede56c3_8cddb70353)
        value_10 = _roots.keep(None)
        state.global____npm_cache_packages_087394cbb9aede56c3_391f4e7c4c = _Cell(value_10, True)
        state._global_roots.append(state.global____npm_cache_packages_087394cbb9aede56c3_391f4e7c4c)
        value_11 = _roots.keep(None)
        state.global____npm_cache_packages_087394cbb9aede56c3_c21eae7d88 = _Cell(value_11, True)
        state._global_roots.append(state.global____npm_cache_packages_087394cbb9aede56c3_c21eae7d88)
        value_12 = _roots.keep(None)
        state.global____npm_cache_packages_087394cbb9aede56c3_ccb792ed08 = _Cell(value_12, True)
        state._global_roots.append(state.global____npm_cache_packages_087394cbb9aede56c3_ccb792ed08)
        value_13 = _roots.keep(None)
        state.global____npm_cache_packages_087394cbb9aede56c3_af632a4efd = _Cell(value_13, True)
        state._global_roots.append(state.global____npm_cache_packages_087394cbb9aede56c3_af632a4efd)
        value_14 = _roots.keep(None)
        state.global____npm_cache_packages_087394cbb9aede56c3_3398c545c5 = _Cell(value_14, True)
        state._global_roots.append(state.global____npm_cache_packages_087394cbb9aede56c3_3398c545c5)
        value_15 = _roots.keep(None)
        state.global____npm_cache_packages_087394cbb9aede56c3_84adbe6124 = _Cell(value_15, True)
        state._global_roots.append(state.global____npm_cache_packages_087394cbb9aede56c3_84adbe6124)
        value_16 = _roots.keep(None)
        state.global____npm_cache_packages_087394cbb9aede56c3_4676c1257b = _Cell(value_16, True)
        state._global_roots.append(state.global____npm_cache_packages_087394cbb9aede56c3_4676c1257b)
        value_17 = _roots.keep(None)
        state.global____npm_cache_packages_087394cbb9aede56c3_b1a88d6664 = _Cell(value_17, True)
        state._global_roots.append(state.global____npm_cache_packages_087394cbb9aede56c3_b1a88d6664)
        value_18 = _roots.keep(None)
        state.global____npm_cache_packages_087394cbb9aede56c3_0313a76909 = _Cell(value_18, True)
        state._global_roots.append(state.global____npm_cache_packages_087394cbb9aede56c3_0313a76909)
        value_19 = _roots.keep(None)
        state.global____npm_cache_packages_087394cbb9aede56c3_0096e51c9c = _Cell(value_19, True)
        state._global_roots.append(state.global____npm_cache_packages_087394cbb9aede56c3_0096e51c9c)
        value_20 = _roots.keep(None)
        state.global____npm_cache_packages_087394cbb9aede56c3_0663b3565f = _Cell(value_20, True)
        state._global_roots.append(state.global____npm_cache_packages_087394cbb9aede56c3_0663b3565f)
        value_21 = _roots.keep(None)
        state.global____npm_cache_packages_087394cbb9aede56c3_d60a5945f8 = _Cell(value_21, True)
        state._global_roots.append(state.global____npm_cache_packages_087394cbb9aede56c3_d60a5945f8)
        value_22 = _roots.keep(None)
        state.global____npm_cache_packages_087394cbb9aede56c3_c68188dd14 = _Cell(value_22, True)
        state._global_roots.append(state.global____npm_cache_packages_087394cbb9aede56c3_c68188dd14)
        value_23 = _roots.keep(None)
        state.global____npm_cache_packages_087394cbb9aede56c3_12e9879dab = _Cell(value_23, True)
        state._global_roots.append(state.global____npm_cache_packages_087394cbb9aede56c3_12e9879dab)
        value_24 = unit_42c03ace01dc.fn____npm_cache_packages_087394cbb9aede56c3_8788ec9094(state)
        _roots.operands[-1].append(value_24)
        state.global____npm_cache_packages_087394cbb9aede56c3_bb1289fe47.value = value_24
        value_25 = unit_42c03ace01dc.fn____npm_cache_packages_087394cbb9aede56c3_1d8e63afa0(state)
        _roots.operands[-1].append(value_25)
        state.global____npm_cache_packages_087394cbb9aede56c3_3f128e60b3.value = value_25
        value_26 = unit_42c03ace01dc.fn____npm_cache_packages_087394cbb9aede56c3_2d8e922c2f(state)
        _roots.operands[-1].append(value_26)
        state.global____npm_cache_packages_087394cbb9aede56c3_da22df2836.value = value_26
        value_27 = unit_42c03ace01dc.fn____npm_cache_packages_087394cbb9aede56c3_924e29c7a2(state)
        _roots.operands[-1].append(value_27)
        state.global____npm_cache_packages_087394cbb9aede56c3_d6a4cfb39f.value = value_27
        value_28 = unit_42c03ace01dc.fn____npm_cache_packages_087394cbb9aede56c3_36b2c1301d(state)
        state.global____npm_cache_packages_087394cbb9aede56c3_b99ed4dbb6.value = value_28
        value_29 = unit_d6ab9f6c6ccb.fn____npm_cache_packages_087394cbb9aede56c3_f64cf90304(state)
        _roots.operands[-1].append(value_29)
        state.global____npm_cache_packages_087394cbb9aede56c3_9977c4e5ba.value = value_29
        value_30 = unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_11329f04be(state)
        _roots.operands[-1].append(value_30)
        state.global____npm_cache_packages_087394cbb9aede56c3_8e4e690c31.value = value_30
        value_31 = unit_51912b912434.fn____npm_cache_packages_087394cbb9aede56c3_5535edc19c(state)
        _roots.operands[-1].append(value_31)
        state.global____npm_cache_packages_087394cbb9aede56c3_4d473bbe2d.value = value_31
        value_32 = unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_dbbc850f73(state)
        _roots.operands[-1].append(value_32)
        state.global____npm_cache_packages_087394cbb9aede56c3_8cddb70353.value = value_32
        value_33 = unit_51912b912434.fn____npm_cache_packages_087394cbb9aede56c3_f34a873120(state)
        _roots.operands[-1].append(value_33)
        state.global____npm_cache_packages_087394cbb9aede56c3_391f4e7c4c.value = value_33
        value_34 = unit_2abf66c5db29.fn____npm_cache_packages_087394cbb9aede56c3_fd14d91851(state)
        _roots.operands[-1].append(value_34)
        state.global____npm_cache_packages_087394cbb9aede56c3_c21eae7d88.value = value_34
        value_35 = unit_b3812b289ee3.fn____npm_cache_packages_087394cbb9aede56c3_665a11052d(state)
        _roots.operands[-1].append(value_35)
        state.global____npm_cache_packages_087394cbb9aede56c3_ccb792ed08.value = value_35
        value_36 = unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_7426fa3534(state)
        _roots.operands[-1].append(value_36)
        state.global____npm_cache_packages_087394cbb9aede56c3_af632a4efd.value = value_36
        value_37 = unit_8b118f05f99e.fn____npm_cache_packages_087394cbb9aede56c3_170a23ea12(state)
        _roots.operands[-1].append(value_37)
        state.global____npm_cache_packages_087394cbb9aede56c3_3398c545c5.value = value_37
        value_38 = unit_071eec8ac670.fn____npm_cache_packages_087394cbb9aede56c3_85749f0f58(state)
        _roots.operands[-1].append(value_38)
        state.global____npm_cache_packages_087394cbb9aede56c3_84adbe6124.value = value_38
        value_39 = unit_856f53a0b353.fn____npm_cache_packages_087394cbb9aede56c3_113421d860(state)
        _roots.operands[-1].append(value_39)
        state.global____npm_cache_packages_087394cbb9aede56c3_4676c1257b.value = value_39
        value_40 = unit_963d89728c4c.fn____npm_cache_packages_087394cbb9aede56c3_b81c8c63eb(state)
        _roots.operands[-1].append(value_40)
        state.global____npm_cache_packages_087394cbb9aede56c3_b1a88d6664.value = value_40
        value_41 = unit_b3812b289ee3.fn____npm_cache_packages_087394cbb9aede56c3_1c00a9bf3c(state)
        _roots.operands[-1].append(value_41)
        state.global____npm_cache_packages_087394cbb9aede56c3_0313a76909.value = value_41
        value_42 = unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_a27fe36a90(state)
        _roots.operands[-1].append(value_42)
        state.global____npm_cache_packages_087394cbb9aede56c3_0096e51c9c.value = value_42
        value_43 = unit_88a0b801dd28.fn____npm_cache_packages_087394cbb9aede56c3_222211751e(state)
        _roots.operands[-1].append(value_43)
        state.global____npm_cache_packages_087394cbb9aede56c3_0663b3565f.value = value_43
        value_44 = unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_eaabc67ddb(state)
        _roots.operands[-1].append(value_44)
        state.global____npm_cache_packages_087394cbb9aede56c3_d60a5945f8.value = value_44
        value_45 = unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_94e57b3ae6(state)
        _roots.operands[-1].append(value_45)
        state.global____npm_cache_packages_087394cbb9aede56c3_c68188dd14.value = value_45
        value_46 = unit_88a0b801dd28.fn____npm_cache_packages_087394cbb9aede56c3_06c5194a1a(state)
        state.global____npm_cache_packages_087394cbb9aede56c3_12e9879dab.value = value_46

def _initialize(state):
    with state._lock:
        state._require_open()
        if "pcc_npm_zustand" in state._packages: return
        if "pcc_npm_zustand" in state._package_errors: raise state._package_errors["pcc_npm_zustand"]
        initialize_pcc_js(state)
        initialize_pcc_node_runtime(state)
        try:
            _initialize_globals(state)
        except BaseException as error:
            state._package_errors["pcc_npm_zustand"] = error
            raise
        state._packages.add("pcc_npm_zustand")

class Program:
    def __init__(self, context=None, *, entry_mode=None):
        self.context = _Context(False if entry_mode is None else entry_mode) if context is None else context
        if not isinstance(self.context, _Context): raise TypeError('incompatible execution context')
        if entry_mode is not None and self.context._entry_mode != entry_mode: raise ValueError('context entry role differs')
        with self.context._lock:
            _initialize(self.context)

    def close(self):
        self.context.close()

    def __enter__(self):
        self.context._require_open()
        return self

    def __exit__(self, *ignored):
        self.close()

    def call(self, name, *args):
        state = self.context
        with state._lock:
            state._require_open()
            raise KeyError(name)

    def run(self):
        return None
