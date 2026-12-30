# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_e51eb19105 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e51eb19105(state, local_t2p_l111_90fcc95819_0, local_t2p_l112_d2555c70f0_1, local_t2p_l113_2af19f2002_2, local_t2p_l114_c1b047f1d0_3, local_t2p_l115_7d3eede67d_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e51eb19105"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e51eb19105, unit_3d0c4d3b503e, unit_73e301235121, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e51eb19105:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e51eb19105 = True
    with state._heap.frame(state, (local_t2p_l111_90fcc95819_0, local_t2p_l112_d2555c70f0_1, local_t2p_l113_2af19f2002_2, local_t2p_l114_c1b047f1d0_3, local_t2p_l115_7d3eede67d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("_a")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l116_1b5eaeac14_8 = value_8
                _roots.scopes[-1].append(local_t2p_l116_1b5eaeac14_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l116_1b5eaeac14_8
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l114_c1b047f1d0_3.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell("_zod")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_16, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l117_eddef7ff3e_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l117_eddef7ff3e_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = local_t2p_l117_eddef7ff3e_18
                    value_21 = value_20.tag
                    value_22 = value_21 == 0
                    value_23 = value_22
                    if not value_22:
                        value_24 = local_t2p_l117_eddef7ff3e_18
                        value_25 = value_24.tag
                        value_26 = value_25 == 1
                        value_23 = value_26
                    if value_23:
                        with _roots.heap.scope_context:
                            try:
                                value_28 = local_t2p_l114_c1b047f1d0_3.get()
                                local_t2p_l118_0f6ac37989_28 = value_28
                                _roots.scopes[-1].append(local_t2p_l118_0f6ac37989_28)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_30 = "_zod"
                                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                                local_t2p_l119_ee62bc8e3f_31 = value_31
                                _roots.scopes[-1].append(local_t2p_l119_ee62bc8e3f_31)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_33 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_33)
                                            local_t2p_l120_83e9545801_33 = value_33
                                            _roots.scopes[-1].append(local_t2p_l120_83e9545801_33)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_35 = local_t2p_l120_83e9545801_33
                                        value_36 = value_35
                                    local_t2p_l121_e79894b9e9_36 = value_36
                                    _roots.scopes[-1].append(local_t2p_l121_e79894b9e9_36)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_38 = local_t2p_l118_0f6ac37989_28
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = local_t2p_l119_ee62bc8e3f_31
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = local_t2p_l121_e79894b9e9_36
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(True)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_39, value_41, value_43, value_44)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_46 = local_t2p_l121_e79894b9e9_36
                                value_47 = value_46
                            value_48 = _roots.keep(value_47)
                        value_27 = value_48
                    else:
                        value_49 = local_t2p_l117_eddef7ff3e_18
                        value_27 = value_49
                    value_50 = _roots.keep(value_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_51 = local_t2p_l114_c1b047f1d0_3.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell("_zod")
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_52, value_53)
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l122_6062ad4e09_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l122_6062ad4e09_54)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_56 = "def"
                        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
                        local_t2p_l123_b768544202_57 = value_57
                        _roots.scopes[-1].append(local_t2p_l123_b768544202_57)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_59 = local_t2p_l115_7d3eede67d_4.get()
                            local_t2p_l124_90f030d837_59 = value_59
                            _roots.scopes[-1].append(local_t2p_l124_90f030d837_59)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_61 = local_t2p_l122_6062ad4e09_54
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = local_t2p_l123_b768544202_57
                            value_64 = _Cell(value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = local_t2p_l124_90f030d837_59
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = _Cell(True)
                            _stmt_stack[-1].append(value_67)
                            value_68 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_62, value_64, value_66, value_67)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_69 = local_t2p_l124_90f030d837_59
                        value_70 = value_69
                    value_71 = _roots.keep(value_70)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_72 = local_t2p_l114_c1b047f1d0_3.get()
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell("_zod")
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_73, value_74)
                                    _stmt_stack[-1].append(value_75)
                                    local_t2p_l125_dfc203f750_75 = value_75
                                    _roots.scopes[-1].append(local_t2p_l125_dfc203f750_75)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_77 = local_t2p_l116_1b5eaeac14_8
                                    value_78 = _Cell(value_77)
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = local_t2p_l125_dfc203f750_75
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_78, value_80)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_82 = local_t2p_l125_dfc203f750_75
                                value_83 = value_82
                            value_84 = _roots.keep(value_83)
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell("onattach")
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_85, value_86)
                        _stmt_stack[-1].append(value_87)
                        local_t2p_l126_a538c967b7_87 = value_87
                        _roots.scopes[-1].append(local_t2p_l126_a538c967b7_87)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_89 = local_t2p_l126_a538c967b7_87
                    value_90 = value_89.tag
                    value_91 = value_90 == 0
                    value_92 = value_91
                    if not value_91:
                        value_93 = local_t2p_l126_a538c967b7_87
                        value_94 = value_93.tag
                        value_95 = value_94 == 1
                        value_92 = value_95
                    if value_92:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_97 = local_t2p_l116_1b5eaeac14_8
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_98)
                                _stmt_stack[-1].append(value_99)
                                local_t2p_l127_ca7e0756c7_99 = value_99
                                _roots.scopes[-1].append(local_t2p_l127_ca7e0756c7_99)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_101 = "onattach"
                                value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_101,))
                                local_t2p_l128_3a025aedb1_102 = value_102
                                _roots.scopes[-1].append(local_t2p_l128_3a025aedb1_102)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_104 = _Vector([], 0)
                                            local_t2p_l129_56603719a4_104 = _roots.bind(_Cell(value_104))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_106 = _roots.keep(local_t2p_l129_56603719a4_104)
                                        value_107 = value_106
                                    value_108 = _Cell(value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_108)
                                    _stmt_stack[-1].append(value_109)
                                    local_t2p_l130_57da4bd172_109 = value_109
                                    _roots.scopes[-1].append(local_t2p_l130_57da4bd172_109)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_111 = local_t2p_l127_ca7e0756c7_99
                                    value_112 = _Cell(value_111)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = local_t2p_l128_3a025aedb1_102
                                    value_114 = _Cell(value_113)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = local_t2p_l130_57da4bd172_109
                                    value_116 = _Cell(value_115)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = _Cell(True)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_112, value_114, value_116, value_117)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_119 = local_t2p_l130_57da4bd172_109
                                value_120 = value_119
                            value_121 = _roots.keep(value_120)
                        value_96 = value_121
                    else:
                        value_122 = local_t2p_l126_a538c967b7_87
                        value_96 = value_122
                    value_123 = _roots.keep(value_96)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_124)
                return value_124
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ca0fb653cb = False
def fn____npm_cache_packages_e149b34141797f1bdf_ca0fb653cb(state, local_t2p_l478_ae37251f97_0, local_t2p_l479_05409d6a8c_1, local_t2p_l480_3616a0eccc_2, local_t2p_l481_b96326ab50_3, local_t2p_l482_951451dd01_4, local_t2p_l483_22f2ebc3d5_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ca0fb653cb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ca0fb653cb, unit_232313f05355, unit_27fa1200fdb8, unit_3d0c4d3b503e, unit_5f1acd6a945c, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ca0fb653cb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ca0fb653cb = True
    with state._heap.frame(state, (local_t2p_l478_ae37251f97_0, local_t2p_l479_05409d6a8c_1, local_t2p_l480_3616a0eccc_2, local_t2p_l481_b96326ab50_3, local_t2p_l482_951451dd01_4, local_t2p_l483_22f2ebc3d5_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("input")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l484_6f79ce13b2_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = _Cell("size")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l485_5c45851d91_13 = value_13
                _roots.scopes[-1].append(local_t2p_l485_5c45851d91_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l484_6f79ce13b2_9.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l483_22f2ebc3d5_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("value")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l485_5c45851d91_13
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l484_6f79ce13b2_9.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("size")
                _stmt_stack[-1].append(value_29)
                value_30 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_24, value_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l485_5c45851d91_13
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l479_05409d6a8c_1.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell("minimum")
                _stmt_stack[-1].append(value_39)
                value_40 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell("Ge")
                _stmt_stack[-1].append(value_42)
                value_43 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_36, value_41, value_42)
                value_44 = value_43
                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_44,))
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_46)
                if value_47:
                    try:
                        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_48)
                        return value_48
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l483_22f2ebc3d5_5.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell("issues")
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_50, value_51)
                        _stmt_stack[-1].append(value_52)
                        local_t2p_l486_cac44bebe9_52 = value_52
                        _roots.scopes[-1].append(local_t2p_l486_cac44bebe9_52)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_54 = local_t2p_l486_cac44bebe9_52
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = "push"
                        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_55, value_58)
                        _stmt_stack[-1].append(value_59)
                        local_t2p_l487_b0a398fc1c_59 = value_59
                        _roots.scopes[-1].append(local_t2p_l487_b0a398fc1c_59)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_61 = local_t2p_l486_cac44bebe9_52
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = local_t2p_l487_b0a398fc1c_59
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_62, value_64)
                        _stmt_stack[-1].append(value_65)
                        local_t2p_l488_78b76163f2_65 = value_65
                        _roots.scopes[-1].append(local_t2p_l488_78b76163f2_65)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_67 = local_t2p_l488_78b76163f2_65
                    value_68 = _Cell(value_67)
                    _stmt_stack[-1].append(value_68)
                    value_69 = local_t2p_l486_cac44bebe9_52
                    value_70 = _Cell(value_69)
                    _stmt_stack[-1].append(value_70)
                    value_71 = local_t2p_l487_b0a398fc1c_59
                    value_72 = _Cell(value_71)
                    _stmt_stack[-1].append(value_72)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_73 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_73)
                                    local_t2p_l489_42336b02b8_73 = value_73
                                    _roots.scopes[-1].append(local_t2p_l489_42336b02b8_73)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_75 = local_t2p_l489_42336b02b8_73
                                    value_76 = _Cell(value_75)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell("origin")
                                    _stmt_stack[-1].append(value_77)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_78 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                            _stmt_stack[-1].append(value_78)
                                            value_79 = _Cell(value_78)
                                            _stmt_stack[-1].append(value_79)
                                            value_80 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_79)
                                            _stmt_stack[-1].append(value_80)
                                            local_t2p_l490_58e23165ad_80 = value_80
                                            _roots.scopes[-1].append(local_t2p_l490_58e23165ad_80)
                                        with _roots.heap.statement_context:
                                            value_82 = local_t2p_l490_58e23165ad_80
                                            value_83 = _Cell(value_82)
                                            _stmt_stack[-1].append(value_83)
                                            value_84 = "getSizableOrigin"
                                            value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
                                            _stmt_stack[-1].append(value_85)
                                            value_86 = _Cell(value_85)
                                            _stmt_stack[-1].append(value_86)
                                            value_87 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_83, value_86)
                                            _stmt_stack[-1].append(value_87)
                                            local_t2p_l491_126243e8fb_87 = value_87
                                            _roots.scopes[-1].append(local_t2p_l491_126243e8fb_87)
                                        with _roots.heap.statement_context:
                                            value_89 = local_t2p_l490_58e23165ad_80
                                            value_90 = _Cell(value_89)
                                            _stmt_stack[-1].append(value_90)
                                            value_91 = local_t2p_l491_126243e8fb_87
                                            value_92 = _Cell(value_91)
                                            _stmt_stack[-1].append(value_92)
                                            value_93 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_90, value_92)
                                            _stmt_stack[-1].append(value_93)
                                            local_t2p_l492_e3178678e3_93 = value_93
                                            _roots.scopes[-1].append(local_t2p_l492_e3178678e3_93)
                                        value_95 = local_t2p_l492_e3178678e3_93
                                        value_96 = _Cell(value_95)
                                        _stmt_stack[-1].append(value_96)
                                        value_97 = local_t2p_l490_58e23165ad_80
                                        value_98 = _Cell(value_97)
                                        _stmt_stack[-1].append(value_98)
                                        value_99 = local_t2p_l491_126243e8fb_87
                                        value_100 = _Cell(value_99)
                                        _stmt_stack[-1].append(value_100)
                                        def value_101():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_102 = local_t2p_l484_6f79ce13b2_9.get()
                                                    _stmt_stack[-1].append(value_102)
                                                    value_103 = _Cell(value_102)
                                                    _stmt_stack[-1].append(value_103)
                                                    value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_103)
                                                    _stmt_stack[-1].append(value_104)
                                                    value_105 = _Cell(value_104)
                                                    _stmt_stack[-1].append(value_105)
                                                    value_106 = _roots.keep(_Vector([value_105], 1))
                                                    local_t2p_l493_fa8f39ed4f_106 = _roots.bind(_Cell(value_106))
                                                value_108 = _roots.keep(local_t2p_l493_fa8f39ed4f_106)
                                                value_109 = value_108
                                            return value_109
                                        value_110 = _roots.keep(value_101())
                                        value_111 = _Cell(value_110)
                                        _stmt_stack[-1].append(value_111)
                                        value_112 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_96, value_98, value_100, value_111)
                                        _stmt_stack[-1].append(value_112)
                                        value_113 = value_112
                                    value_114 = _Cell(value_113)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_76, value_77, value_114)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_116 = local_t2p_l489_42336b02b8_73
                                    value_117 = _Cell(value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = _Cell("code")
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = "too_small"
                                    value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_119,))
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell(value_120)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_117, value_118, value_121)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_123 = local_t2p_l489_42336b02b8_73
                                    value_124 = _Cell(value_123)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = _Cell("minimum")
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = local_t2p_l479_05409d6a8c_1.get()
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = _Cell(value_126)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = _Cell("minimum")
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_127, value_128)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = _Cell(value_129)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_124, value_125, value_130)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_132 = local_t2p_l489_42336b02b8_73
                                    value_133 = _Cell(value_132)
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = _Cell("inclusive")
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = True
                                    value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_135,))
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = _Cell(value_136)
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_133, value_134, value_137)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_139 = local_t2p_l489_42336b02b8_73
                                    value_140 = _Cell(value_139)
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = _Cell("input")
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = local_t2p_l484_6f79ce13b2_9.get()
                                    _stmt_stack[-1].append(value_142)
                                    value_143 = _Cell(value_142)
                                    _stmt_stack[-1].append(value_143)
                                    value_144 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_143)
                                    _stmt_stack[-1].append(value_144)
                                    value_145 = _Cell(value_144)
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_140, value_141, value_145)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_147 = local_t2p_l489_42336b02b8_73
                                    value_148 = _Cell(value_147)
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = _Cell("inst")
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = local_t2p_l478_ae37251f97_0.get()
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = _Cell(value_150)
                                    _stmt_stack[-1].append(value_151)
                                    value_152 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_148, value_149, value_151)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_153 = local_t2p_l489_42336b02b8_73
                                    value_154 = _Cell(value_153)
                                    _stmt_stack[-1].append(value_154)
                                    value_155 = _Cell("continue")
                                    _stmt_stack[-1].append(value_155)
                                    value_156 = local_t2p_l479_05409d6a8c_1.get()
                                    _stmt_stack[-1].append(value_156)
                                    value_157 = _Cell(value_156)
                                    _stmt_stack[-1].append(value_157)
                                    value_158 = _Cell("abort")
                                    _stmt_stack[-1].append(value_158)
                                    value_159 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_157, value_158)
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = _Cell(value_159)
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_160)
                                    value_162 = not (value_161)
                                    value_163 = value_162
                                    value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_163,))
                                    _stmt_stack[-1].append(value_164)
                                    value_165 = _Cell(value_164)
                                    _stmt_stack[-1].append(value_165)
                                    value_166 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_154, value_155, value_165)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_167 = local_t2p_l489_42336b02b8_73
                                value_168 = value_167
                            value_169 = _Cell(value_168)
                            _stmt_stack[-1].append(value_169)
                            value_170 = _roots.keep(_Vector([value_169], 1))
                            local_t2p_l494_ab787e6efb_170 = _roots.bind(_Cell(value_170))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_172 = _roots.keep(local_t2p_l494_ab787e6efb_170)
                        value_173 = value_172
                    value_174 = _Cell(value_173)
                    _stmt_stack[-1].append(value_174)
                    value_175 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_68, value_70, value_72, value_174)
                    _stmt_stack[-1].append(value_175)
                    value_176 = value_175
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_177)
                return value_177
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c18d37e28c = False
def fn____npm_cache_packages_e149b34141797f1bdf_c18d37e28c(state, local_t2p_l917_2f1829726b_0, local_t2p_l918_0317907e44_1, local_t2p_l919_656cf0cafa_2, local_t2p_l920_69fd72e8f7_3, local_t2p_l921_7b8cf40a5a_4, local_t2p_l922_ec6882db8b_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c18d37e28c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c18d37e28c, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c18d37e28c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c18d37e28c = True
    with state._heap.frame(state, (local_t2p_l917_2f1829726b_0, local_t2p_l918_0317907e44_1, local_t2p_l919_656cf0cafa_2, local_t2p_l920_69fd72e8f7_3, local_t2p_l921_7b8cf40a5a_4, local_t2p_l922_ec6882db8b_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l922_ec6882db8b_5.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("value")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l923_8eaca52f49_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l923_8eaca52f49_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l923_8eaca52f49_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "startsWith"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l924_90476d8159_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l924_90476d8159_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l923_8eaca52f49_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l924_90476d8159_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l925_62f5dd8f2e_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l925_62f5dd8f2e_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l925_62f5dd8f2e_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l923_8eaca52f49_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l924_90476d8159_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_31 = local_t2p_l918_0317907e44_1.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell("prefix")
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_32, value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _roots.keep(_Vector([value_35], 1))
                            local_t2p_l926_b296909323_36 = _roots.bind(_Cell(value_36))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_38 = _roots.keep(local_t2p_l926_b296909323_36)
                        value_39 = value_38
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_26, value_28, value_30, value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = value_41
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_43)
                if value_44:
                    try:
                        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_45)
                        return value_45
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l922_ec6882db8b_5.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell("issues")
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_47, value_48)
                        _stmt_stack[-1].append(value_49)
                        local_t2p_l927_7bd715d3ff_49 = value_49
                        _roots.scopes[-1].append(local_t2p_l927_7bd715d3ff_49)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_51 = local_t2p_l927_7bd715d3ff_49
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = "push"
                        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_52, value_55)
                        _stmt_stack[-1].append(value_56)
                        local_t2p_l928_9ea648a8e3_56 = value_56
                        _roots.scopes[-1].append(local_t2p_l928_9ea648a8e3_56)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_58 = local_t2p_l927_7bd715d3ff_49
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = local_t2p_l928_9ea648a8e3_56
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_59, value_61)
                        _stmt_stack[-1].append(value_62)
                        local_t2p_l929_04d031ed53_62 = value_62
                        _roots.scopes[-1].append(local_t2p_l929_04d031ed53_62)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_64 = local_t2p_l929_04d031ed53_62
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = local_t2p_l927_7bd715d3ff_49
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = local_t2p_l928_9ea648a8e3_56
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_70 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_70)
                                    local_t2p_l930_8fc8a77fd2_70 = value_70
                                    _roots.scopes[-1].append(local_t2p_l930_8fc8a77fd2_70)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_72 = local_t2p_l930_8fc8a77fd2_70
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell("origin")
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = "string"
                                    value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_73, value_74, value_77)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_79 = local_t2p_l930_8fc8a77fd2_70
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = _Cell("code")
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = "invalid_format"
                                    value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_82,))
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_80, value_81, value_84)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_86 = local_t2p_l930_8fc8a77fd2_70
                                    value_87 = _Cell(value_86)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = _Cell("format")
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = "starts_with"
                                    value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_87, value_88, value_91)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_93 = local_t2p_l930_8fc8a77fd2_70
                                    value_94 = _Cell(value_93)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = _Cell("prefix")
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = local_t2p_l918_0317907e44_1.get()
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = _Cell(value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = _Cell("prefix")
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_97, value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = _Cell(value_99)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_94, value_95, value_100)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_102 = local_t2p_l930_8fc8a77fd2_70
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = _Cell("input")
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = local_t2p_l922_ec6882db8b_5.get()
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = _Cell(value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = _Cell("value")
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_106, value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = _Cell(value_108)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_103, value_104, value_109)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_111 = local_t2p_l930_8fc8a77fd2_70
                                    value_112 = _Cell(value_111)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = _Cell("inst")
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = local_t2p_l917_2f1829726b_0.get()
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = _Cell(value_114)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_112, value_113, value_115)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_117 = local_t2p_l930_8fc8a77fd2_70
                                    value_118 = _Cell(value_117)
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = _Cell("continue")
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = local_t2p_l918_0317907e44_1.get()
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell(value_120)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = _Cell("abort")
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_121, value_122)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell(value_123)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_124)
                                    value_126 = not (value_125)
                                    value_127 = value_126
                                    value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_127,))
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = _Cell(value_128)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_118, value_119, value_129)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_131 = local_t2p_l930_8fc8a77fd2_70
                                value_132 = value_131
                            value_133 = _Cell(value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = _roots.keep(_Vector([value_133], 1))
                            local_t2p_l931_ee078de018_134 = _roots.bind(_Cell(value_134))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_136 = _roots.keep(local_t2p_l931_ee078de018_134)
                        value_137 = value_136
                    value_138 = _Cell(value_137)
                    _stmt_stack[-1].append(value_138)
                    value_139 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_65, value_67, value_69, value_138)
                    _stmt_stack[-1].append(value_139)
                    value_140 = value_139
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_141)
                return value_141
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cfcf8b0282 = False
def fn____npm_cache_packages_e149b34141797f1bdf_cfcf8b0282(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cfcf8b0282"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cfcf8b0282, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cfcf8b0282:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cfcf8b0282 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("numericOriginMap")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8e30ce22b9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8e30ce22b9(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8e30ce22b9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e30ce22b9, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e30ce22b9:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e30ce22b9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodCheckProperty")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
