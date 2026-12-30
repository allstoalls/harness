# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_ui_primitives_src_client_71ffd7e7d3 = False
def fn_packages_client_ui_primitives_src_client_71ffd7e7d3(state, local_t2p_l32497_dc63d94fd7_0, local_t2p_l32498_9efba732ae_1, local_t2p_l32499_ff837fea00_2, local_t2p_l32500_4ddb024f7c_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_71ffd7e7d3"
    global _linked_fn_packages_client_ui_primitives_src_client_71ffd7e7d3, unit_232313f05355, unit_327198920797, unit_51fda80c043a, unit_54c15ed27d95, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_8b300091eaac, unit_8b67329c2df2, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c0be01d7a087, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_fa6768f26563, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_71ffd7e7d3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_react_dom.units import index_2930bff7b6 as unit_327198920797
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_react.units import jsx_runtime_f863ed3915 as unit_54c15ed27d95
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.packages.client.ui_primitives.src.client import Toast_module_4dedd6c6e9 as unit_8b300091eaac
        from pcc_js.runtime.units.runtime_source import jsx_25e8e43c2a as unit_8b67329c2df2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_react.units import index_10445c2f51 as unit_c0be01d7a087
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_71ffd7e7d3 = True
    with state._heap.frame(state, (local_t2p_l32497_dc63d94fd7_0, local_t2p_l32498_9efba732ae_1, local_t2p_l32499_ff837fea00_2, local_t2p_l32500_4ddb024f7c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l32500_4ddb024f7c_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l32501_2794d5c43e_8 = value_8
                _roots.scopes[-1].append(local_t2p_l32501_2794d5c43e_8)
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
                value_10 = local_t2p_l32501_2794d5c43e_8
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("text")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l32502_10caa7f7b2_14 = value_14
                _roots.scopes[-1].append(local_t2p_l32502_10caa7f7b2_14)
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
                value_16 = local_t2p_l32501_2794d5c43e_8
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("icon")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l32503_b4e337272c_20 = _roots.bind(_Cell(value_20))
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
                value_22 = local_t2p_l32501_2794d5c43e_8
                value_23 = _storage._copy_722c8d56560652(value_22, False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("tone")
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l32504_acd554b966_26 = value_26
                _roots.scopes[-1].append(local_t2p_l32504_acd554b966_26)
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
                value_28 = local_t2p_l32501_2794d5c43e_8
                value_29 = _storage._copy_722c8d56560652(value_28, False)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("anchor")
                _stmt_stack[-1].append(value_31)
                value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                local_t2p_l32505_cc1124ae53_32 = value_32
                _roots.scopes[-1].append(local_t2p_l32505_cc1124ae53_32)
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
                        value_34 = local_t2p_l32501_2794d5c43e_8
                        value_35 = _storage._copy_722c8d56560652(value_34, False)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell("holdMs")
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, value_37)
                        _stmt_stack[-1].append(value_38)
                        local_t2p_l32506_63314eab9c_38 = value_38
                        _roots.scopes[-1].append(local_t2p_l32506_63314eab9c_38)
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
                    value_40 = local_t2p_l32506_63314eab9c_38
                    value_41 = _storage._copy_722c8d56560652(value_40, False)
                    _stmt_stack[-1].append(value_41)
                    value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_42)
                    value_43 = _storage._equal_722c8d56560652(value_41, value_42)
                    if value_43:
                        value_45 = state.global_packages_client_ui_primitives_src_client_bf44eb6dbf.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell("HOLD_MS")
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_46, value_47)
                        _stmt_stack[-1].append(value_48)
                        value_44 = value_48
                    else:
                        value_49 = local_t2p_l32506_63314eab9c_38
                        value_50 = _storage._copy_722c8d56560652(value_49, False)
                        _stmt_stack[-1].append(value_50)
                        value_44 = value_50
                    value_51 = _roots.keep(value_44)
                local_t2p_l32507_a642808549_51 = _roots.bind(_Cell(value_51))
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
                value_53 = local_t2p_l32501_2794d5c43e_8
                value_54 = _storage._copy_722c8d56560652(value_53, False)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell("actions")
                _stmt_stack[-1].append(value_56)
                value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_55, value_56)
                _stmt_stack[-1].append(value_57)
                local_t2p_l32508_6fe8d6cddd_57 = _roots.bind(_Cell(value_57))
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
                value_59 = local_t2p_l32501_2794d5c43e_8
                value_60 = _storage._copy_722c8d56560652(value_59, False)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell("onDone")
                _stmt_stack[-1].append(value_62)
                value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_61, value_62)
                _stmt_stack[-1].append(value_63)
                local_t2p_l32509_f3600ea1ac_63 = value_63
                _roots.scopes[-1].append(local_t2p_l32509_f3600ea1ac_63)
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
                value_65 = _Cell("latestOnDone")
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(False)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_65, value_66)
                _stmt_stack[-1].append(value_67)
                local_t2p_l32510_ac1491ceab_67 = value_67
                _roots.scopes[-1].append(local_t2p_l32510_ac1491ceab_67)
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
                value_69 = _Cell("left")
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(False)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_69, value_70)
                _stmt_stack[-1].append(value_71)
                local_t2p_l32511_5db65b74fe_71 = _roots.bind(_Cell(value_71))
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
                value_73 = _Cell("setLeft")
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(False)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_73, value_74)
                _stmt_stack[-1].append(value_75)
                local_t2p_l32512_a0e9dbb8b5_75 = value_75
                _roots.scopes[-1].append(local_t2p_l32512_a0e9dbb8b5_75)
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
                value_77 = local_t2p_l32510_ac1491ceab_67
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_79 = state.global____npm_cache_packages_40d85676dee7ae0556_51b73e8781.get()
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell("__moduleExports")
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell("__moduleExports")
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_80, value_81, value_82)
                        _stmt_stack[-1].append(value_83)
                        local_t2p_l32513_0748a761cb_83 = value_83
                        _roots.scopes[-1].append(local_t2p_l32513_0748a761cb_83)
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
                        value_85 = local_t2p_l32513_0748a761cb_83
                        value_86 = _storage._copy_722c8d56560652(value_85, False)
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = "useRef"
                        value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_88,))
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_87, value_90)
                        _stmt_stack[-1].append(value_91)
                        local_t2p_l32514_ac5d4f76b0_91 = value_91
                        _roots.scopes[-1].append(local_t2p_l32514_ac5d4f76b0_91)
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
                        value_93 = local_t2p_l32513_0748a761cb_83
                        value_94 = _storage._copy_722c8d56560652(value_93, False)
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = local_t2p_l32514_ac5d4f76b0_91
                        value_97 = _storage._copy_722c8d56560652(value_96, False)
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_95, value_98)
                        _stmt_stack[-1].append(value_99)
                        local_t2p_l32515_ca621eb7e4_99 = value_99
                        _roots.scopes[-1].append(local_t2p_l32515_ca621eb7e4_99)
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
                    value_101 = local_t2p_l32515_ca621eb7e4_99
                    value_102 = _storage._copy_722c8d56560652(value_101, False)
                    _stmt_stack[-1].append(value_102)
                    value_103 = _Cell(value_102)
                    _stmt_stack[-1].append(value_103)
                    value_104 = local_t2p_l32513_0748a761cb_83
                    value_105 = _storage._copy_722c8d56560652(value_104, False)
                    _stmt_stack[-1].append(value_105)
                    value_106 = _Cell(value_105)
                    _stmt_stack[-1].append(value_106)
                    value_107 = local_t2p_l32514_ac5d4f76b0_91
                    value_108 = _storage._copy_722c8d56560652(value_107, False)
                    _stmt_stack[-1].append(value_108)
                    value_109 = _Cell(value_108)
                    _stmt_stack[-1].append(value_109)
                    with _roots.heap.scope_context:
                        try:
                            value_110 = local_t2p_l32509_f3600ea1ac_63
                            value_111 = _storage._copy_722c8d56560652(value_110, False)
                            value_112 = _Cell(value_111)
                            value_113 = _Vector([value_112], 1)
                            local_t2p_l32516_7748ddf64d_113 = _roots.bind(_Cell(value_113))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_115 = _roots.keep(local_t2p_l32516_7748ddf64d_113)
                        value_116 = value_115
                    value_117 = _Cell(value_116)
                    _stmt_stack[-1].append(value_117)
                    value_118 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_103, value_106, value_109, value_117)
                    _stmt_stack[-1].append(value_118)
                    value_119 = value_118
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_78, value_120)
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
                        value_122 = state.global____npm_cache_packages_40d85676dee7ae0556_51b73e8781.get()
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = _Cell("__moduleExports")
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell("__moduleExports")
                        _stmt_stack[-1].append(value_125)
                        value_126 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_123, value_124, value_125)
                        _stmt_stack[-1].append(value_126)
                        local_t2p_l32517_fae0feee06_126 = value_126
                        _roots.scopes[-1].append(local_t2p_l32517_fae0feee06_126)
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
                        value_128 = local_t2p_l32517_fae0feee06_126
                        value_129 = _storage._copy_722c8d56560652(value_128, False)
                        _stmt_stack[-1].append(value_129)
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = "useLayoutEffect"
                        value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_131,))
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_130, value_133)
                        _stmt_stack[-1].append(value_134)
                        local_t2p_l32518_0727f89180_134 = value_134
                        _roots.scopes[-1].append(local_t2p_l32518_0727f89180_134)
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
                        value_136 = local_t2p_l32517_fae0feee06_126
                        value_137 = _storage._copy_722c8d56560652(value_136, False)
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = local_t2p_l32518_0727f89180_134
                        value_140 = _storage._copy_722c8d56560652(value_139, False)
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_138, value_141)
                        _stmt_stack[-1].append(value_142)
                        local_t2p_l32519_520ce385b7_142 = value_142
                        _roots.scopes[-1].append(local_t2p_l32519_520ce385b7_142)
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
                    value_144 = local_t2p_l32519_520ce385b7_142
                    value_145 = _storage._copy_722c8d56560652(value_144, False)
                    _stmt_stack[-1].append(value_145)
                    value_146 = _Cell(value_145)
                    _stmt_stack[-1].append(value_146)
                    value_147 = local_t2p_l32517_fae0feee06_126
                    value_148 = _storage._copy_722c8d56560652(value_147, False)
                    _stmt_stack[-1].append(value_148)
                    value_149 = _Cell(value_148)
                    _stmt_stack[-1].append(value_149)
                    value_150 = local_t2p_l32518_0727f89180_134
                    value_151 = _storage._copy_722c8d56560652(value_150, False)
                    _stmt_stack[-1].append(value_151)
                    value_152 = _Cell(value_151)
                    _stmt_stack[-1].append(value_152)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_153 = _Cell("")
                            _stmt_stack[-1].append(value_153)
                            value_154 = _Cell(0.0)
                            _stmt_stack[-1].append(value_154)
                            value_155 = _Cell("")
                            _stmt_stack[-1].append(value_155)
                            value_156 = _Cell(False)
                            _stmt_stack[-1].append(value_156)
                            value_157 = _Cell(True)
                            _stmt_stack[-1].append(value_157)
                            value_158 = local_t2p_l32509_f3600ea1ac_63
                            value_159 = _storage._copy_722c8d56560652(value_158, False)
                            _stmt_stack[-1].append(value_159)
                            value_160 = _Cell(value_159)
                            _stmt_stack[-1].append(value_160)
                            value_161 = local_t2p_l32510_ac1491ceab_67
                            value_162 = _Cell(value_161)
                            _stmt_stack[-1].append(value_162)
                            def value_163(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return fn_packages_client_ui_primitives_src_client_c45654d640(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_164 = capture0.get()
                                    value_165 = _storage._copy_722c8d56560652(value_164, True)
                                    value_166 = _Cell(value_165)
                                    value_167 = capture1.get()
                                    value_168 = _Cell(value_167)
                                    return value_163(value_166, value_168)
                                return _Function(fn_packages_client_ui_primitives_src_client_c45654d640, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_c45654d640), (state, capture0, capture1,))
                            value_169 = _roots.keep(value_163(value_160, value_162))
                            value_170 = _Cell(value_169)
                            _stmt_stack[-1].append(value_170)
                            value_171 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_153, value_154, value_155, value_156, value_157, value_170)
                            _stmt_stack[-1].append(value_171)
                            value_172 = _Cell(value_171)
                            _stmt_stack[-1].append(value_172)
                            with _roots.heap.scope_context:
                                try:
                                    value_173 = local_t2p_l32509_f3600ea1ac_63
                                    value_174 = _storage._copy_722c8d56560652(value_173, False)
                                    value_175 = _Cell(value_174)
                                    value_176 = _Vector([value_175], 1)
                                    local_t2p_l32520_685a84b63d_176 = _roots.bind(_Cell(value_176))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_178 = _roots.keep(local_t2p_l32520_685a84b63d_176)
                                value_179 = value_178
                            value_180 = _Cell(value_179)
                            _stmt_stack[-1].append(value_180)
                            value_181 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_180)
                            _stmt_stack[-1].append(value_181)
                            value_182 = _Cell(value_181)
                            _stmt_stack[-1].append(value_182)
                            value_183 = _roots.keep(_Vector([value_172, value_182], 2))
                            local_t2p_l32521_8b67465ef8_183 = _roots.bind(_Cell(value_183))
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
                        value_185 = _roots.keep(local_t2p_l32521_8b67465ef8_183)
                        value_186 = value_185
                    value_187 = _Cell(value_186)
                    _stmt_stack[-1].append(value_187)
                    value_188 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_146, value_149, value_152, value_187)
                    _stmt_stack[-1].append(value_188)
                    value_189 = value_188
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
                        value_190 = state.global____npm_cache_packages_40d85676dee7ae0556_51b73e8781.get()
                        _stmt_stack[-1].append(value_190)
                        value_191 = _Cell(value_190)
                        _stmt_stack[-1].append(value_191)
                        value_192 = _Cell("__moduleExports")
                        _stmt_stack[-1].append(value_192)
                        value_193 = _Cell("__moduleExports")
                        _stmt_stack[-1].append(value_193)
                        value_194 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_191, value_192, value_193)
                        _stmt_stack[-1].append(value_194)
                        local_t2p_l32522_5752d0117b_194 = value_194
                        _roots.scopes[-1].append(local_t2p_l32522_5752d0117b_194)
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
                        value_196 = local_t2p_l32522_5752d0117b_194
                        value_197 = _storage._copy_722c8d56560652(value_196, False)
                        _stmt_stack[-1].append(value_197)
                        value_198 = _Cell(value_197)
                        _stmt_stack[-1].append(value_198)
                        value_199 = "useEffect"
                        value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_199,))
                        _stmt_stack[-1].append(value_200)
                        value_201 = _Cell(value_200)
                        _stmt_stack[-1].append(value_201)
                        value_202 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_198, value_201)
                        _stmt_stack[-1].append(value_202)
                        local_t2p_l32523_10e07f7618_202 = value_202
                        _roots.scopes[-1].append(local_t2p_l32523_10e07f7618_202)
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
                        value_204 = local_t2p_l32522_5752d0117b_194
                        value_205 = _storage._copy_722c8d56560652(value_204, False)
                        _stmt_stack[-1].append(value_205)
                        value_206 = _Cell(value_205)
                        _stmt_stack[-1].append(value_206)
                        value_207 = local_t2p_l32523_10e07f7618_202
                        value_208 = _storage._copy_722c8d56560652(value_207, False)
                        _stmt_stack[-1].append(value_208)
                        value_209 = _Cell(value_208)
                        _stmt_stack[-1].append(value_209)
                        value_210 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_206, value_209)
                        _stmt_stack[-1].append(value_210)
                        local_t2p_l32524_4d53b56186_210 = value_210
                        _roots.scopes[-1].append(local_t2p_l32524_4d53b56186_210)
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
                    value_212 = local_t2p_l32524_4d53b56186_210
                    value_213 = _storage._copy_722c8d56560652(value_212, False)
                    _stmt_stack[-1].append(value_213)
                    value_214 = _Cell(value_213)
                    _stmt_stack[-1].append(value_214)
                    value_215 = local_t2p_l32522_5752d0117b_194
                    value_216 = _storage._copy_722c8d56560652(value_215, False)
                    _stmt_stack[-1].append(value_216)
                    value_217 = _Cell(value_216)
                    _stmt_stack[-1].append(value_217)
                    value_218 = local_t2p_l32523_10e07f7618_202
                    value_219 = _storage._copy_722c8d56560652(value_218, False)
                    _stmt_stack[-1].append(value_219)
                    value_220 = _Cell(value_219)
                    _stmt_stack[-1].append(value_220)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_221 = _Cell("")
                            _stmt_stack[-1].append(value_221)
                            value_222 = _Cell(0.0)
                            _stmt_stack[-1].append(value_222)
                            value_223 = _Cell("")
                            _stmt_stack[-1].append(value_223)
                            value_224 = _Cell(False)
                            _stmt_stack[-1].append(value_224)
                            value_225 = _Cell(True)
                            _stmt_stack[-1].append(value_225)
                            value_226 = local_t2p_l32507_a642808549_51.get()
                            _stmt_stack[-1].append(value_226)
                            value_227 = _storage._copy_722c8d56560652(value_226, False)
                            _stmt_stack[-1].append(value_227)
                            value_228 = _Cell(value_227)
                            _stmt_stack[-1].append(value_228)
                            value_229 = local_t2p_l32510_ac1491ceab_67
                            value_230 = _Cell(value_229)
                            _stmt_stack[-1].append(value_230)
                            def value_231(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return fn_packages_client_ui_primitives_src_client_99637c0af1(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_232 = capture0.get()
                                    value_233 = _storage._copy_722c8d56560652(value_232, True)
                                    value_234 = _Cell(value_233)
                                    value_235 = capture1.get()
                                    value_236 = _Cell(value_235)
                                    return value_231(value_234, value_236)
                                return _Function(fn_packages_client_ui_primitives_src_client_99637c0af1, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_99637c0af1), (state, capture0, capture1,))
                            value_237 = _roots.keep(value_231(value_228, value_230))
                            value_238 = _Cell(value_237)
                            _stmt_stack[-1].append(value_238)
                            value_239 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_221, value_222, value_223, value_224, value_225, value_238)
                            _stmt_stack[-1].append(value_239)
                            value_240 = _Cell(value_239)
                            _stmt_stack[-1].append(value_240)
                            with _roots.heap.scope_context:
                                try:
                                    value_241 = local_t2p_l32507_a642808549_51.get()
                                    value_242 = _storage._copy_722c8d56560652(value_241, False)
                                    value_243 = _Cell(value_242)
                                    value_244 = _Vector([value_243], 1)
                                    local_t2p_l32525_5bfff94fc2_244 = _roots.bind(_Cell(value_244))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_246 = _roots.keep(local_t2p_l32525_5bfff94fc2_244)
                                value_247 = value_246
                            value_248 = _Cell(value_247)
                            _stmt_stack[-1].append(value_248)
                            value_249 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_248)
                            _stmt_stack[-1].append(value_249)
                            value_250 = _Cell(value_249)
                            _stmt_stack[-1].append(value_250)
                            value_251 = _roots.keep(_Vector([value_240, value_250], 2))
                            local_t2p_l32526_f47845921d_251 = _roots.bind(_Cell(value_251))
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
                        value_253 = _roots.keep(local_t2p_l32526_f47845921d_251)
                        value_254 = value_253
                    value_255 = _Cell(value_254)
                    _stmt_stack[-1].append(value_255)
                    value_256 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_214, value_217, value_220, value_255)
                    _stmt_stack[-1].append(value_256)
                    value_257 = value_256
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
                        value_258 = state.global____npm_cache_packages_40d85676dee7ae0556_51b73e8781.get()
                        _stmt_stack[-1].append(value_258)
                        value_259 = _Cell(value_258)
                        _stmt_stack[-1].append(value_259)
                        value_260 = _Cell("__moduleExports")
                        _stmt_stack[-1].append(value_260)
                        value_261 = _Cell("__moduleExports")
                        _stmt_stack[-1].append(value_261)
                        value_262 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_259, value_260, value_261)
                        _stmt_stack[-1].append(value_262)
                        local_t2p_l32527_80919e9be8_262 = value_262
                        _roots.scopes[-1].append(local_t2p_l32527_80919e9be8_262)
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
                        value_264 = local_t2p_l32527_80919e9be8_262
                        value_265 = _storage._copy_722c8d56560652(value_264, False)
                        _stmt_stack[-1].append(value_265)
                        value_266 = _Cell(value_265)
                        _stmt_stack[-1].append(value_266)
                        value_267 = "useState"
                        value_268 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_267,))
                        _stmt_stack[-1].append(value_268)
                        value_269 = _Cell(value_268)
                        _stmt_stack[-1].append(value_269)
                        value_270 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_266, value_269)
                        _stmt_stack[-1].append(value_270)
                        local_t2p_l32528_fd46df6f5e_270 = value_270
                        _roots.scopes[-1].append(local_t2p_l32528_fd46df6f5e_270)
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
                        value_272 = local_t2p_l32527_80919e9be8_262
                        value_273 = _storage._copy_722c8d56560652(value_272, False)
                        _stmt_stack[-1].append(value_273)
                        value_274 = _Cell(value_273)
                        _stmt_stack[-1].append(value_274)
                        value_275 = local_t2p_l32528_fd46df6f5e_270
                        value_276 = _storage._copy_722c8d56560652(value_275, False)
                        _stmt_stack[-1].append(value_276)
                        value_277 = _Cell(value_276)
                        _stmt_stack[-1].append(value_277)
                        value_278 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_274, value_277)
                        _stmt_stack[-1].append(value_278)
                        local_t2p_l32529_933928f620_278 = value_278
                        _roots.scopes[-1].append(local_t2p_l32529_933928f620_278)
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
                    value_280 = local_t2p_l32529_933928f620_278
                    value_281 = _storage._copy_722c8d56560652(value_280, False)
                    _stmt_stack[-1].append(value_281)
                    value_282 = _Cell(value_281)
                    _stmt_stack[-1].append(value_282)
                    value_283 = local_t2p_l32527_80919e9be8_262
                    value_284 = _storage._copy_722c8d56560652(value_283, False)
                    _stmt_stack[-1].append(value_284)
                    value_285 = _Cell(value_284)
                    _stmt_stack[-1].append(value_285)
                    value_286 = local_t2p_l32528_fd46df6f5e_270
                    value_287 = _storage._copy_722c8d56560652(value_286, False)
                    _stmt_stack[-1].append(value_287)
                    value_288 = _Cell(value_287)
                    _stmt_stack[-1].append(value_288)
                    with _roots.heap.scope_context:
                        try:
                            value_289 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            value_290 = _Cell(value_289)
                            value_291 = _Vector([value_290], 1)
                            local_t2p_l32530_44e9eeb563_291 = _roots.bind(_Cell(value_291))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_293 = _roots.keep(local_t2p_l32530_44e9eeb563_291)
                        value_294 = value_293
                    value_295 = _Cell(value_294)
                    _stmt_stack[-1].append(value_295)
                    value_296 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_282, value_285, value_288, value_295)
                    _stmt_stack[-1].append(value_296)
                    value_297 = value_296
                value_298 = _Cell(value_297)
                _stmt_stack[-1].append(value_298)
                value_299 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_298)
                _stmt_stack[-1].append(value_299)
                local_t2p_l32531_980b7c22a5_299 = _roots.bind(_Cell(value_299))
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
            with _roots.heap.statement_context:
                value_301 = local_t2p_l32511_5db65b74fe_71.get()
                _stmt_stack[-1].append(value_301)
                value_302 = _Cell(value_301)
                _stmt_stack[-1].append(value_302)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l32532_f1ae277b08_302 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_304 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_306 = local_t2p_l32531_980b7c22a5_299.get()
                                    _stmt_stack[-1].append(value_306)
                                    value_307 = _storage._copy_722c8d56560652(value_306, False)
                                    _stmt_stack[-1].append(value_307)
                                    value_308 = _Cell(value_307)
                                    _stmt_stack[-1].append(value_308)
                                    value_309 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_309)
                                    value_310 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_308, value_309)
                                    _stmt_stack[-1].append(value_310)
                                    local_t2p_l32532_f1ae277b08_302.value = _storage._store_722c8d56560652(local_t2p_l32532_f1ae277b08_302.value, value_310)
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
                            except _Thrown as value_305:
                                if value_305.type_key == "_exception_722c8d56560652":
                                    with _roots.heap.scope_context:
                                        local_t2p_l32533_0668a83d3e_310 = _roots.bind(_Cell(value_305.value))
                                        with _roots.heap.statement_context:
                                            value_312 = None
                                            try:
                                                try:
                                                    def value_314():
                                                        with _roots.heap.statement_context:
                                                            value_315 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_317 = local_t2p_l32531_980b7c22a5_299.get()
                                                                        _stmt_stack[-1].append(value_317)
                                                                        value_318 = _storage._copy_722c8d56560652(value_317, False)
                                                                        _stmt_stack[-1].append(value_318)
                                                                        value_319 = _Cell(value_318)
                                                                        _stmt_stack[-1].append(value_319)
                                                                        value_320 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_319)
                                                                except _Thrown as value_316:
                                                                    if value_316.type_key == "_exception_722c8d56560652":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l32534_a3dc4863bd_320 = _roots.bind(_Cell(value_316.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_316:
                                                                value_315 = value_316
                                                            if not isinstance(value_315, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_315):
                                                                        pass
                                                                except BaseException as value_316:
                                                                    value_315 = value_316
                                                            if value_315 is not None:
                                                                raise value_315
                                                    value_314()
                                                except _Thrown as value_313:
                                                    if value_313.type_key == "_exception_722c8d56560652":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l32535_5068d808ad_321 = _roots.bind(_Cell(value_313.value))
                                                    else:
                                                        raise
                                            except BaseException as value_313:
                                                value_312 = value_313
                                            if not isinstance(value_312, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_312):
                                                        pass
                                                except BaseException as value_313:
                                                    value_312 = value_313
                                            if value_312 is not None:
                                                raise value_312
                                        _stmt_stack.append([])
                                        try:
                                            value_323 = local_t2p_l32533_0668a83d3e_310.get()
                                            _stmt_stack[-1].append(value_323)
                                            value_324 = _storage._copy_722c8d56560652(value_323, False)
                                            _stmt_stack[-1].append(value_324)
                                            raise _Thrown("_exception_722c8d56560652", value_324, True)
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
                                else:
                                    raise
                        except BaseException as value_305:
                            value_304 = value_305
                        if not isinstance(value_304, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_304):
                                    pass
                            except BaseException as value_305:
                                value_304 = value_305
                        if value_304 is not None:
                            raise value_304
                    value_325 = local_t2p_l32532_f1ae277b08_302.get()
                    _stmt_stack[-1].append(value_325)
                    value_326 = _storage._copy_722c8d56560652(value_325, False)
                    _stmt_stack[-1].append(value_326)
                    value_327 = value_326
                value_328 = _Cell(value_327)
                _stmt_stack[-1].append(value_328)
                value_329 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_302, value_328)
            with _roots.heap.statement_context:
                value_330 = local_t2p_l32512_a0e9dbb8b5_75
                value_331 = _Cell(value_330)
                _stmt_stack[-1].append(value_331)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l32536_acd8d356c0_331 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_333 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_335 = local_t2p_l32531_980b7c22a5_299.get()
                                    _stmt_stack[-1].append(value_335)
                                    value_336 = _storage._copy_722c8d56560652(value_335, False)
                                    _stmt_stack[-1].append(value_336)
                                    value_337 = _Cell(value_336)
                                    _stmt_stack[-1].append(value_337)
                                    value_338 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_338)
                                    value_339 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_337, value_338)
                                    _stmt_stack[-1].append(value_339)
                                    local_t2p_l32536_acd8d356c0_331.value = _storage._store_722c8d56560652(local_t2p_l32536_acd8d356c0_331.value, value_339)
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
                            except _Thrown as value_334:
                                if value_334.type_key == "_exception_722c8d56560652":
                                    with _roots.heap.scope_context:
                                        local_t2p_l32537_5582669b41_339 = _roots.bind(_Cell(value_334.value))
                                        with _roots.heap.statement_context:
                                            value_341 = None
                                            try:
                                                try:
                                                    def value_343():
                                                        with _roots.heap.statement_context:
                                                            value_344 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_346 = local_t2p_l32531_980b7c22a5_299.get()
                                                                        _stmt_stack[-1].append(value_346)
                                                                        value_347 = _storage._copy_722c8d56560652(value_346, False)
                                                                        _stmt_stack[-1].append(value_347)
                                                                        value_348 = _Cell(value_347)
                                                                        _stmt_stack[-1].append(value_348)
                                                                        value_349 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_348)
                                                                except _Thrown as value_345:
                                                                    if value_345.type_key == "_exception_722c8d56560652":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l32538_66a46fc2ec_349 = _roots.bind(_Cell(value_345.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_345:
                                                                value_344 = value_345
                                                            if not isinstance(value_344, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_344):
                                                                        pass
                                                                except BaseException as value_345:
                                                                    value_344 = value_345
                                                            if value_344 is not None:
                                                                raise value_344
                                                    value_343()
                                                except _Thrown as value_342:
                                                    if value_342.type_key == "_exception_722c8d56560652":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l32539_46d148e80a_350 = _roots.bind(_Cell(value_342.value))
                                                    else:
                                                        raise
                                            except BaseException as value_342:
                                                value_341 = value_342
                                            if not isinstance(value_341, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_341):
                                                        pass
                                                except BaseException as value_342:
                                                    value_341 = value_342
                                            if value_341 is not None:
                                                raise value_341
                                        _stmt_stack.append([])
                                        try:
                                            value_352 = local_t2p_l32537_5582669b41_339.get()
                                            _stmt_stack[-1].append(value_352)
                                            value_353 = _storage._copy_722c8d56560652(value_352, False)
                                            _stmt_stack[-1].append(value_353)
                                            raise _Thrown("_exception_722c8d56560652", value_353, True)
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
                                else:
                                    raise
                        except BaseException as value_334:
                            value_333 = value_334
                        if not isinstance(value_333, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_333):
                                    pass
                            except BaseException as value_334:
                                value_333 = value_334
                        if value_333 is not None:
                            raise value_333
                    value_354 = local_t2p_l32536_acd8d356c0_331.get()
                    _stmt_stack[-1].append(value_354)
                    value_355 = _storage._copy_722c8d56560652(value_354, False)
                    _stmt_stack[-1].append(value_355)
                    value_356 = value_355
                value_357 = _Cell(value_356)
                _stmt_stack[-1].append(value_357)
                value_358 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_331, value_357)
            _stmt_stack.append([])
            try:
                value_359 = local_t2p_l32531_980b7c22a5_299.get()
                _stmt_stack[-1].append(value_359)
                value_360 = _storage._copy_722c8d56560652(value_359, False)
                _stmt_stack[-1].append(value_360)
                value_361 = _Cell(value_360)
                _stmt_stack[-1].append(value_361)
                value_362 = _Cell(2.0)
                _stmt_stack[-1].append(value_362)
                value_363 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_361, value_362)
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
                        value_364 = state.global____npm_cache_packages_40d85676dee7ae0556_51b73e8781.get()
                        _stmt_stack[-1].append(value_364)
                        value_365 = _Cell(value_364)
                        _stmt_stack[-1].append(value_365)
                        value_366 = _Cell("__moduleExports")
                        _stmt_stack[-1].append(value_366)
                        value_367 = _Cell("__moduleExports")
                        _stmt_stack[-1].append(value_367)
                        value_368 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_365, value_366, value_367)
                        _stmt_stack[-1].append(value_368)
                        local_t2p_l32540_7c1bd2808b_368 = value_368
                        _roots.scopes[-1].append(local_t2p_l32540_7c1bd2808b_368)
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
                        value_370 = local_t2p_l32540_7c1bd2808b_368
                        value_371 = _storage._copy_722c8d56560652(value_370, False)
                        _stmt_stack[-1].append(value_371)
                        value_372 = _Cell(value_371)
                        _stmt_stack[-1].append(value_372)
                        value_373 = "useLayoutEffect"
                        value_374 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_373,))
                        _stmt_stack[-1].append(value_374)
                        value_375 = _Cell(value_374)
                        _stmt_stack[-1].append(value_375)
                        value_376 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_372, value_375)
                        _stmt_stack[-1].append(value_376)
                        local_t2p_l32541_6bbfb072dc_376 = value_376
                        _roots.scopes[-1].append(local_t2p_l32541_6bbfb072dc_376)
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
                        value_378 = local_t2p_l32540_7c1bd2808b_368
                        value_379 = _storage._copy_722c8d56560652(value_378, False)
                        _stmt_stack[-1].append(value_379)
                        value_380 = _Cell(value_379)
                        _stmt_stack[-1].append(value_380)
                        value_381 = local_t2p_l32541_6bbfb072dc_376
                        value_382 = _storage._copy_722c8d56560652(value_381, False)
                        _stmt_stack[-1].append(value_382)
                        value_383 = _Cell(value_382)
                        _stmt_stack[-1].append(value_383)
                        value_384 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_380, value_383)
                        _stmt_stack[-1].append(value_384)
                        local_t2p_l32542_4d1419460f_384 = value_384
                        _roots.scopes[-1].append(local_t2p_l32542_4d1419460f_384)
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
                    value_386 = local_t2p_l32542_4d1419460f_384
                    value_387 = _storage._copy_722c8d56560652(value_386, False)
                    _stmt_stack[-1].append(value_387)
                    value_388 = _Cell(value_387)
                    _stmt_stack[-1].append(value_388)
                    value_389 = local_t2p_l32540_7c1bd2808b_368
                    value_390 = _storage._copy_722c8d56560652(value_389, False)
                    _stmt_stack[-1].append(value_390)
                    value_391 = _Cell(value_390)
                    _stmt_stack[-1].append(value_391)
                    value_392 = local_t2p_l32541_6bbfb072dc_376
                    value_393 = _storage._copy_722c8d56560652(value_392, False)
                    _stmt_stack[-1].append(value_393)
                    value_394 = _Cell(value_393)
                    _stmt_stack[-1].append(value_394)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_395 = _Cell("")
                            _stmt_stack[-1].append(value_395)
                            value_396 = _Cell(0.0)
                            _stmt_stack[-1].append(value_396)
                            value_397 = _Cell("")
                            _stmt_stack[-1].append(value_397)
                            value_398 = _Cell(False)
                            _stmt_stack[-1].append(value_398)
                            value_399 = _Cell(True)
                            _stmt_stack[-1].append(value_399)
                            value_400 = local_t2p_l32505_cc1124ae53_32
                            value_401 = _storage._copy_722c8d56560652(value_400, False)
                            _stmt_stack[-1].append(value_401)
                            value_402 = _Cell(value_401)
                            _stmt_stack[-1].append(value_402)
                            value_403 = local_t2p_l32512_a0e9dbb8b5_75
                            value_404 = _Cell(value_403)
                            _stmt_stack[-1].append(value_404)
                            def value_405(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return fn_packages_client_ui_primitives_src_client_6e8feede43(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_406 = capture0.get()
                                    value_407 = _storage._copy_722c8d56560652(value_406, True)
                                    value_408 = _Cell(value_407)
                                    value_409 = capture1.get()
                                    value_410 = _Cell(value_409)
                                    return value_405(value_408, value_410)
                                return _Function(fn_packages_client_ui_primitives_src_client_6e8feede43, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_6e8feede43), (state, capture0, capture1,))
                            value_411 = _roots.keep(value_405(value_402, value_404))
                            value_412 = _Cell(value_411)
                            _stmt_stack[-1].append(value_412)
                            value_413 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_395, value_396, value_397, value_398, value_399, value_412)
                            _stmt_stack[-1].append(value_413)
                            value_414 = _Cell(value_413)
                            _stmt_stack[-1].append(value_414)
                            with _roots.heap.scope_context:
                                try:
                                    value_415 = local_t2p_l32505_cc1124ae53_32
                                    value_416 = _storage._copy_722c8d56560652(value_415, False)
                                    value_417 = _Cell(value_416)
                                    value_418 = _Vector([value_417], 1)
                                    local_t2p_l32543_57714456ca_418 = _roots.bind(_Cell(value_418))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_420 = _roots.keep(local_t2p_l32543_57714456ca_418)
                                value_421 = value_420
                            value_422 = _Cell(value_421)
                            _stmt_stack[-1].append(value_422)
                            value_423 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_422)
                            _stmt_stack[-1].append(value_423)
                            value_424 = _Cell(value_423)
                            _stmt_stack[-1].append(value_424)
                            value_425 = _roots.keep(_Vector([value_414, value_424], 2))
                            local_t2p_l32544_0c34daffa7_425 = _roots.bind(_Cell(value_425))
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
                        value_427 = _roots.keep(local_t2p_l32544_0c34daffa7_425)
                        value_428 = value_427
                    value_429 = _Cell(value_428)
                    _stmt_stack[-1].append(value_429)
                    value_430 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_388, value_391, value_394, value_429)
                    _stmt_stack[-1].append(value_430)
                    value_431 = value_430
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
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_432 = state.global____npm_cache_packages_6346c0473e77961102_a8319d08c5.get()
                        _stmt_stack[-1].append(value_432)
                        value_433 = _Cell(value_432)
                        _stmt_stack[-1].append(value_433)
                        value_434 = _Cell("__moduleExports")
                        _stmt_stack[-1].append(value_434)
                        value_435 = _Cell("__moduleExports")
                        _stmt_stack[-1].append(value_435)
                        value_436 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_433, value_434, value_435)
                        _stmt_stack[-1].append(value_436)
                        local_t2p_l32545_3dae961fd6_436 = value_436
                        _roots.scopes[-1].append(local_t2p_l32545_3dae961fd6_436)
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
                        value_438 = local_t2p_l32545_3dae961fd6_436
                        value_439 = _storage._copy_722c8d56560652(value_438, False)
                        _stmt_stack[-1].append(value_439)
                        value_440 = _Cell(value_439)
                        _stmt_stack[-1].append(value_440)
                        value_441 = "createPortal"
                        value_442 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_441,))
                        _stmt_stack[-1].append(value_442)
                        value_443 = _Cell(value_442)
                        _stmt_stack[-1].append(value_443)
                        value_444 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_440, value_443)
                        _stmt_stack[-1].append(value_444)
                        local_t2p_l32546_b8e35cfb71_444 = value_444
                        _roots.scopes[-1].append(local_t2p_l32546_b8e35cfb71_444)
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
                        value_446 = local_t2p_l32545_3dae961fd6_436
                        value_447 = _storage._copy_722c8d56560652(value_446, False)
                        _stmt_stack[-1].append(value_447)
                        value_448 = _Cell(value_447)
                        _stmt_stack[-1].append(value_448)
                        value_449 = local_t2p_l32546_b8e35cfb71_444
                        value_450 = _storage._copy_722c8d56560652(value_449, False)
                        _stmt_stack[-1].append(value_450)
                        value_451 = _Cell(value_450)
                        _stmt_stack[-1].append(value_451)
                        value_452 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_448, value_451)
                        _stmt_stack[-1].append(value_452)
                        local_t2p_l32547_f517c704cc_452 = value_452
                        _roots.scopes[-1].append(local_t2p_l32547_f517c704cc_452)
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
                    value_454 = local_t2p_l32547_f517c704cc_452
                    value_455 = _storage._copy_722c8d56560652(value_454, False)
                    _stmt_stack[-1].append(value_455)
                    value_456 = _Cell(value_455)
                    _stmt_stack[-1].append(value_456)
                    value_457 = local_t2p_l32545_3dae961fd6_436
                    value_458 = _storage._copy_722c8d56560652(value_457, False)
                    _stmt_stack[-1].append(value_458)
                    value_459 = _Cell(value_458)
                    _stmt_stack[-1].append(value_459)
                    value_460 = local_t2p_l32546_b8e35cfb71_444
                    value_461 = _storage._copy_722c8d56560652(value_460, False)
                    _stmt_stack[-1].append(value_461)
                    value_462 = _Cell(value_461)
                    _stmt_stack[-1].append(value_462)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_463 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                                    _stmt_stack[-1].append(value_463)
                                    value_464 = _Cell(value_463)
                                    _stmt_stack[-1].append(value_464)
                                    value_465 = _Cell("__moduleExports")
                                    _stmt_stack[-1].append(value_465)
                                    value_466 = _Cell("__moduleExports")
                                    _stmt_stack[-1].append(value_466)
                                    value_467 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_464, value_465, value_466)
                                    _stmt_stack[-1].append(value_467)
                                    local_t2p_l32548_3bb3376c34_467 = value_467
                                    _roots.scopes[-1].append(local_t2p_l32548_3bb3376c34_467)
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
                                    value_469 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                                    _stmt_stack[-1].append(value_469)
                                    value_470 = _Cell(value_469)
                                    _stmt_stack[-1].append(value_470)
                                    value_471 = _Cell("jsxs")
                                    _stmt_stack[-1].append(value_471)
                                    value_472 = _Cell("react/jsx-runtime")
                                    _stmt_stack[-1].append(value_472)
                                    value_473 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_470, value_471, value_472)
                                    _stmt_stack[-1].append(value_473)
                                    local_t2p_l32549_58b0687a3a_473 = value_473
                                    _roots.scopes[-1].append(local_t2p_l32549_58b0687a3a_473)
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
                                    value_475 = "div"
                                    value_476 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_475,))
                                    local_t2p_l32550_a6c4911d17_476 = value_476
                                    _roots.scopes[-1].append(local_t2p_l32550_a6c4911d17_476)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_478 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                    _stmt_stack[-1].append(value_478)
                                    local_t2p_l32551_5d9c53b453_478 = value_478
                                    _roots.scopes[-1].append(local_t2p_l32551_5d9c53b453_478)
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
                                    value_480 = local_t2p_l32551_5d9c53b453_478
                                    value_481 = _storage._copy_722c8d56560652(value_480, False)
                                    _stmt_stack[-1].append(value_481)
                                    value_482 = _Cell(value_481)
                                    _stmt_stack[-1].append(value_482)
                                    value_483 = _Cell("className")
                                    _stmt_stack[-1].append(value_483)
                                    value_484 = state.global_t2p_css_b69782da2bf1814a0d6ce035fbfeb634_6c0f3924cb.get()
                                    _stmt_stack[-1].append(value_484)
                                    value_485 = _Cell(value_484)
                                    _stmt_stack[-1].append(value_485)
                                    value_486 = _Cell("default")
                                    _stmt_stack[-1].append(value_486)
                                    value_487 = _Cell("css")
                                    _stmt_stack[-1].append(value_487)
                                    value_488 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_485, value_486, value_487)
                                    _stmt_stack[-1].append(value_488)
                                    value_489 = _Cell(value_488)
                                    _stmt_stack[-1].append(value_489)
                                    value_490 = _Cell("toast")
                                    _stmt_stack[-1].append(value_490)
                                    value_491 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_489, value_490)
                                    _stmt_stack[-1].append(value_491)
                                    value_492 = _Cell(value_491)
                                    _stmt_stack[-1].append(value_492)
                                    value_493 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_482, value_483, value_492)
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
                                    value_494 = local_t2p_l32551_5d9c53b453_478
                                    value_495 = _storage._copy_722c8d56560652(value_494, False)
                                    _stmt_stack[-1].append(value_495)
                                    value_496 = _Cell(value_495)
                                    _stmt_stack[-1].append(value_496)
                                    value_497 = _Cell("role")
                                    _stmt_stack[-1].append(value_497)
                                    value_498 = _Cell("\"alert\"")
                                    _stmt_stack[-1].append(value_498)
                                    value_499 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAttribute_6286____706e7143b5(state, value_498)
                                    _stmt_stack[-1].append(value_499)
                                    value_500 = _Cell(value_499)
                                    _stmt_stack[-1].append(value_500)
                                    value_501 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_496, value_497, value_500)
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
                                with _roots.heap.statement_context:
                                    value_502 = local_t2p_l32551_5d9c53b453_478
                                    value_503 = _storage._copy_722c8d56560652(value_502, False)
                                    _stmt_stack[-1].append(value_503)
                                    value_504 = _Cell(value_503)
                                    _stmt_stack[-1].append(value_504)
                                    value_505 = _Cell("style")
                                    _stmt_stack[-1].append(value_505)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_506 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                            _stmt_stack[-1].append(value_506)
                                            local_t2p_l32552_e1e2474caf_506 = value_506
                                            _roots.scopes[-1].append(local_t2p_l32552_e1e2474caf_506)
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
                                        with _roots.heap.statement_context:
                                            value_508 = local_t2p_l32552_e1e2474caf_506
                                            value_509 = _storage._copy_722c8d56560652(value_508, False)
                                            _stmt_stack[-1].append(value_509)
                                            value_510 = _Cell(value_509)
                                            _stmt_stack[-1].append(value_510)
                                            value_511 = local_t2p_l32511_5db65b74fe_71.get()
                                            _stmt_stack[-1].append(value_511)
                                            value_512 = _Cell(value_511)
                                            _stmt_stack[-1].append(value_512)
                                            value_513 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_512)
                                            _stmt_stack[-1].append(value_513)
                                            value_514 = _Cell(value_513)
                                            _stmt_stack[-1].append(value_514)
                                            value_515 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                            _stmt_stack[-1].append(value_515)
                                            value_516 = _Cell(value_515)
                                            _stmt_stack[-1].append(value_516)
                                            value_517 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_514, value_516)
                                            value_518 = value_517
                                            value_519 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_518,))
                                            _stmt_stack[-1].append(value_519)
                                            value_520 = _Cell(value_519)
                                            _stmt_stack[-1].append(value_520)
                                            value_521 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_520)
                                            if value_521:
                                                def value_523():
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_524 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                                            _stmt_stack[-1].append(value_524)
                                                            local_t2p_l32553_07c0841655_524 = value_524
                                                            _roots.scopes[-1].append(local_t2p_l32553_07c0841655_524)
                                                        value_526 = local_t2p_l32553_07c0841655_524
                                                        value_527 = _storage._copy_722c8d56560652(value_526, False)
                                                        _stmt_stack[-1].append(value_527)
                                                        value_528 = value_527
                                                    return value_528
                                                value_529 = _roots.keep(value_523())
                                                value_522 = value_529
                                            else:
                                                def value_530():
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_531 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                                            _stmt_stack[-1].append(value_531)
                                                            local_t2p_l32554_5a60f503d2_531 = value_531
                                                            _roots.scopes[-1].append(local_t2p_l32554_5a60f503d2_531)
                                                        with _roots.heap.statement_context:
                                                            value_533 = local_t2p_l32554_5a60f503d2_531
                                                            value_534 = _storage._copy_722c8d56560652(value_533, False)
                                                            _stmt_stack[-1].append(value_534)
                                                            value_535 = _Cell(value_534)
                                                            _stmt_stack[-1].append(value_535)
                                                            value_536 = _Cell("left")
                                                            _stmt_stack[-1].append(value_536)
                                                            value_537 = local_t2p_l32511_5db65b74fe_71.get()
                                                            _stmt_stack[-1].append(value_537)
                                                            value_538 = _Cell(value_537)
                                                            _stmt_stack[-1].append(value_538)
                                                            value_539 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_538)
                                                            _stmt_stack[-1].append(value_539)
                                                            value_540 = _Cell(value_539)
                                                            _stmt_stack[-1].append(value_540)
                                                            value_541 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_535, value_536, value_540)
                                                        value_542 = local_t2p_l32554_5a60f503d2_531
                                                        value_543 = _storage._copy_722c8d56560652(value_542, False)
                                                        _stmt_stack[-1].append(value_543)
                                                        value_544 = value_543
                                                    return value_544
                                                value_545 = _roots.keep(value_530())
                                                value_522 = value_545
                                            value_546 = _Cell(value_522)
                                            _stmt_stack[-1].append(value_546)
                                            value_547 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_510, value_546)
                                        with _roots.heap.statement_context:
                                            value_548 = local_t2p_l32552_e1e2474caf_506
                                            value_549 = _storage._copy_722c8d56560652(value_548, False)
                                            _stmt_stack[-1].append(value_549)
                                            value_550 = _Cell(value_549)
                                            _stmt_stack[-1].append(value_550)
                                            value_551 = _Cell("--dsh-toast-hold")
                                            _stmt_stack[-1].append(value_551)
                                            value_552 = ""
                                            value_553 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_552,))
                                            _stmt_stack[-1].append(value_553)
                                            value_554 = _Cell(value_553)
                                            _stmt_stack[-1].append(value_554)
                                            value_555 = _Cell("String")
                                            _stmt_stack[-1].append(value_555)
                                            value_556 = _Cell(True)
                                            _stmt_stack[-1].append(value_556)
                                            value_557 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_555, value_556)
                                            _stmt_stack[-1].append(value_557)
                                            value_558 = _Cell(value_557)
                                            _stmt_stack[-1].append(value_558)
                                            value_559 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_559)
                                            value_560 = _Cell(value_559)
                                            _stmt_stack[-1].append(value_560)
                                            def value_561():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_562 = local_t2p_l32507_a642808549_51.get()
                                                        value_563 = _storage._copy_722c8d56560652(value_562, False)
                                                        value_564 = _Cell(value_563)
                                                        value_565 = _Vector([value_564], 1)
                                                        local_t2p_l32555_bed3d8c7da_565 = _roots.bind(_Cell(value_565))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_567 = _roots.keep(local_t2p_l32555_bed3d8c7da_565)
                                                    value_568 = value_567
                                                return value_568
                                            value_569 = _roots.keep(value_561())
                                            value_570 = _Cell(value_569)
                                            _stmt_stack[-1].append(value_570)
                                            value_571 = _Cell("String")
                                            _stmt_stack[-1].append(value_571)
                                            value_572 = _Cell(True)
                                            _stmt_stack[-1].append(value_572)
                                            value_573 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_558, value_560, value_570, value_571, value_572)
                                            _stmt_stack[-1].append(value_573)
                                            value_574 = _Cell(value_573)
                                            _stmt_stack[-1].append(value_574)
                                            value_575 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_574)
                                            _stmt_stack[-1].append(value_575)
                                            value_576 = _Cell(value_575)
                                            _stmt_stack[-1].append(value_576)
                                            value_577 = "ms"
                                            value_578 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_577,))
                                            _stmt_stack[-1].append(value_578)
                                            value_579 = _Cell(value_578)
                                            _stmt_stack[-1].append(value_579)
                                            value_580 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_576, value_579)
                                            _stmt_stack[-1].append(value_580)
                                            value_581 = _Cell(value_580)
                                            _stmt_stack[-1].append(value_581)
                                            value_582 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_554, value_581)
                                            _stmt_stack[-1].append(value_582)
                                            value_583 = _Cell(value_582)
                                            _stmt_stack[-1].append(value_583)
                                            value_584 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_550, value_551, value_583)
                                        value_585 = local_t2p_l32552_e1e2474caf_506
                                        value_586 = _storage._copy_722c8d56560652(value_585, False)
                                        _stmt_stack[-1].append(value_586)
                                        value_587 = value_586
                                    value_588 = _Cell(value_587)
                                    _stmt_stack[-1].append(value_588)
                                    value_589 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_504, value_505, value_588)
                                try:
                                    value_590 = _Vector([], 0)
                                    local_t2p_l32556_460ae2bfc6_590 = _roots.bind(_Cell(value_590))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_592 = _roots.keep(local_t2p_l32556_460ae2bfc6_590)
                                    value_593 = _Cell(value_592)
                                    _stmt_stack[-1].append(value_593)
                                    value_594 = _Cell("\n      ")
                                    _stmt_stack[-1].append(value_594)
                                    value_595 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAppendText_7406____1660082526(state, value_593, value_594)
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
                                with _roots.heap.statement_context:
                                    value_596 = local_t2p_l32556_460ae2bfc6_590.get()
                                    _stmt_stack[-1].append(value_596)
                                    value_597 = local_t2p_l32504_acd554b966_26
                                    value_598 = _storage._copy_722c8d56560652(value_597, False)
                                    _stmt_stack[-1].append(value_598)
                                    value_599 = _Cell(value_598)
                                    _stmt_stack[-1].append(value_599)
                                    value_600 = "success"
                                    value_601 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_600,))
                                    _stmt_stack[-1].append(value_601)
                                    value_602 = _Cell(value_601)
                                    _stmt_stack[-1].append(value_602)
                                    value_603 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_599, value_602)
                                    value_604 = value_603
                                    value_605 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_604,))
                                    _stmt_stack[-1].append(value_605)
                                    value_606 = _Cell(value_605)
                                    _stmt_stack[-1].append(value_606)
                                    value_607 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_606)
                                    if value_607:
                                        def value_609():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_610 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                                                    _stmt_stack[-1].append(value_610)
                                                    value_611 = _Cell(value_610)
                                                    _stmt_stack[-1].append(value_611)
                                                    value_612 = _Cell("__moduleExports")
                                                    _stmt_stack[-1].append(value_612)
                                                    value_613 = _Cell("__moduleExports")
                                                    _stmt_stack[-1].append(value_613)
                                                    value_614 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_611, value_612, value_613)
                                                    _stmt_stack[-1].append(value_614)
                                                    local_t2p_l32557_037662e81b_614 = value_614
                                                    _roots.scopes[-1].append(local_t2p_l32557_037662e81b_614)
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
                                                    value_616 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                                                    _stmt_stack[-1].append(value_616)
                                                    value_617 = _Cell(value_616)
                                                    _stmt_stack[-1].append(value_617)
                                                    value_618 = _Cell("jsx")
                                                    _stmt_stack[-1].append(value_618)
                                                    value_619 = _Cell("react/jsx-runtime")
                                                    _stmt_stack[-1].append(value_619)
                                                    value_620 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_617, value_618, value_619)
                                                    _stmt_stack[-1].append(value_620)
                                                    local_t2p_l32558_82c3415ed8_620 = value_620
                                                    _roots.scopes[-1].append(local_t2p_l32558_82c3415ed8_620)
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
                                                    value_622 = "span"
                                                    value_623 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_622,))
                                                    local_t2p_l32559_bf89fcb8da_623 = value_623
                                                    _roots.scopes[-1].append(local_t2p_l32559_bf89fcb8da_623)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_625 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                                    _stmt_stack[-1].append(value_625)
                                                    local_t2p_l32560_9f9158a882_625 = value_625
                                                    _roots.scopes[-1].append(local_t2p_l32560_9f9158a882_625)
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
                                                    value_627 = local_t2p_l32560_9f9158a882_625
                                                    value_628 = _storage._copy_722c8d56560652(value_627, False)
                                                    _stmt_stack[-1].append(value_628)
                                                    value_629 = _Cell(value_628)
                                                    _stmt_stack[-1].append(value_629)
                                                    value_630 = _Cell("className")
                                                    _stmt_stack[-1].append(value_630)
                                                    value_631 = ""
                                                    value_632 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_631,))
                                                    _stmt_stack[-1].append(value_632)
                                                    value_633 = _Cell(value_632)
                                                    _stmt_stack[-1].append(value_633)
                                                    value_634 = state.global_t2p_css_b69782da2bf1814a0d6ce035fbfeb634_6c0f3924cb.get()
                                                    _stmt_stack[-1].append(value_634)
                                                    value_635 = _Cell(value_634)
                                                    _stmt_stack[-1].append(value_635)
                                                    value_636 = _Cell("default")
                                                    _stmt_stack[-1].append(value_636)
                                                    value_637 = _Cell("css")
                                                    _stmt_stack[-1].append(value_637)
                                                    value_638 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_635, value_636, value_637)
                                                    _stmt_stack[-1].append(value_638)
                                                    value_639 = _Cell(value_638)
                                                    _stmt_stack[-1].append(value_639)
                                                    value_640 = _Cell("icon")
                                                    _stmt_stack[-1].append(value_640)
                                                    value_641 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_639, value_640)
                                                    _stmt_stack[-1].append(value_641)
                                                    value_642 = _Cell(value_641)
                                                    _stmt_stack[-1].append(value_642)
                                                    value_643 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_642)
                                                    _stmt_stack[-1].append(value_643)
                                                    value_644 = _Cell(value_643)
                                                    _stmt_stack[-1].append(value_644)
                                                    value_645 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_633, value_644)
                                                    _stmt_stack[-1].append(value_645)
                                                    value_646 = _Cell(value_645)
                                                    _stmt_stack[-1].append(value_646)
                                                    value_647 = " "
                                                    value_648 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_647,))
                                                    _stmt_stack[-1].append(value_648)
                                                    value_649 = _Cell(value_648)
                                                    _stmt_stack[-1].append(value_649)
                                                    value_650 = state.global_t2p_css_b69782da2bf1814a0d6ce035fbfeb634_6c0f3924cb.get()
                                                    _stmt_stack[-1].append(value_650)
                                                    value_651 = _Cell(value_650)
                                                    _stmt_stack[-1].append(value_651)
                                                    value_652 = _Cell("default")
                                                    _stmt_stack[-1].append(value_652)
                                                    value_653 = _Cell("css")
                                                    _stmt_stack[-1].append(value_653)
                                                    value_654 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_651, value_652, value_653)
                                                    _stmt_stack[-1].append(value_654)
                                                    value_655 = _Cell(value_654)
                                                    _stmt_stack[-1].append(value_655)
                                                    value_656 = _Cell("success")
                                                    _stmt_stack[-1].append(value_656)
                                                    value_657 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_655, value_656)
                                                    _stmt_stack[-1].append(value_657)
                                                    value_658 = _Cell(value_657)
                                                    _stmt_stack[-1].append(value_658)
                                                    value_659 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_658)
                                                    _stmt_stack[-1].append(value_659)
                                                    value_660 = _Cell(value_659)
                                                    _stmt_stack[-1].append(value_660)
                                                    value_661 = ""
                                                    value_662 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_661,))
                                                    _stmt_stack[-1].append(value_662)
                                                    value_663 = _Cell(value_662)
                                                    _stmt_stack[-1].append(value_663)
                                                    value_664 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_660, value_663)
                                                    _stmt_stack[-1].append(value_664)
                                                    value_665 = _Cell(value_664)
                                                    _stmt_stack[-1].append(value_665)
                                                    value_666 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_649, value_665)
                                                    _stmt_stack[-1].append(value_666)
                                                    value_667 = _Cell(value_666)
                                                    _stmt_stack[-1].append(value_667)
                                                    value_668 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_646, value_667)
                                                    _stmt_stack[-1].append(value_668)
                                                    value_669 = _Cell(value_668)
                                                    _stmt_stack[-1].append(value_669)
                                                    value_670 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_629, value_630, value_669)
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
                                                    value_671 = local_t2p_l32560_9f9158a882_625
                                                    value_672 = _storage._copy_722c8d56560652(value_671, False)
                                                    _stmt_stack[-1].append(value_672)
                                                    value_673 = _Cell(value_672)
                                                    _stmt_stack[-1].append(value_673)
                                                    value_674 = _Cell("aria-hidden")
                                                    _stmt_stack[-1].append(value_674)
                                                    value_675 = True
                                                    value_676 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_675,))
                                                    _stmt_stack[-1].append(value_676)
                                                    value_677 = _Cell(value_676)
                                                    _stmt_stack[-1].append(value_677)
                                                    value_678 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_673, value_674, value_677)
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
                                                    value_679 = _Vector([], 0)
                                                    local_t2p_l32561_54bc2a4e32_679 = value_679
                                                    _roots.scopes[-1].append(local_t2p_l32561_54bc2a4e32_679)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    value_681 = local_t2p_l32561_54bc2a4e32_679
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_682 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                                                            _stmt_stack[-1].append(value_682)
                                                            value_683 = _Cell(value_682)
                                                            _stmt_stack[-1].append(value_683)
                                                            value_684 = _Cell("__moduleExports")
                                                            _stmt_stack[-1].append(value_684)
                                                            value_685 = _Cell("__moduleExports")
                                                            _stmt_stack[-1].append(value_685)
                                                            value_686 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_683, value_684, value_685)
                                                            _stmt_stack[-1].append(value_686)
                                                            local_t2p_l32562_ef1e6f0119_686 = value_686
                                                            _roots.scopes[-1].append(local_t2p_l32562_ef1e6f0119_686)
                                                        with _roots.heap.statement_context:
                                                            value_688 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                                                            _stmt_stack[-1].append(value_688)
                                                            value_689 = _Cell(value_688)
                                                            _stmt_stack[-1].append(value_689)
                                                            value_690 = _Cell("jsx")
                                                            _stmt_stack[-1].append(value_690)
                                                            value_691 = _Cell("react/jsx-runtime")
                                                            _stmt_stack[-1].append(value_691)
                                                            value_692 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_689, value_690, value_691)
                                                            _stmt_stack[-1].append(value_692)
                                                            local_t2p_l32563_93a29de315_692 = value_692
                                                            _roots.scopes[-1].append(local_t2p_l32563_93a29de315_692)
                                                        with _roots.heap.statement_context:
                                                            value_694 = state.global_packages_client_ui_primitives_src_client_018722a065.get()
                                                            _stmt_stack[-1].append(value_694)
                                                            value_695 = _Cell(value_694)
                                                            _stmt_stack[-1].append(value_695)
                                                            value_696 = _Cell("IconCheckCircleOutlineRegular")
                                                            _stmt_stack[-1].append(value_696)
                                                            value_697 = _Cell("IconCheckCircleOutlineRegular")
                                                            _stmt_stack[-1].append(value_697)
                                                            value_698 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_695, value_696, value_697)
                                                            _stmt_stack[-1].append(value_698)
                                                            local_t2p_l32564_eed8dcfd59_698 = value_698
                                                            _roots.scopes[-1].append(local_t2p_l32564_eed8dcfd59_698)
                                                        with _roots.heap.statement_context:
                                                            value_700 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                                            _stmt_stack[-1].append(value_700)
                                                            local_t2p_l32565_36aaac4488_700 = value_700
                                                            _roots.scopes[-1].append(local_t2p_l32565_36aaac4488_700)
                                                        try:
                                                            value_702 = _Vector([], 0)
                                                            local_t2p_l32566_03534aa5dc_702 = value_702
                                                            _roots.scopes[-1].append(local_t2p_l32566_03534aa5dc_702)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_704 = local_t2p_l32563_93a29de315_692
                                                        value_705 = _storage._copy_722c8d56560652(value_704, False)
                                                        _stmt_stack[-1].append(value_705)
                                                        value_706 = _Cell(value_705)
                                                        _stmt_stack[-1].append(value_706)
                                                        value_707 = local_t2p_l32562_ef1e6f0119_686
                                                        value_708 = _storage._copy_722c8d56560652(value_707, False)
                                                        _stmt_stack[-1].append(value_708)
                                                        value_709 = _Cell(value_708)
                                                        _stmt_stack[-1].append(value_709)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_710 = local_t2p_l32564_eed8dcfd59_698
                                                                value_711 = _storage._copy_722c8d56560652(value_710, False)
                                                                value_712 = _Cell(value_711)
                                                                value_713 = local_t2p_l32565_36aaac4488_700
                                                                value_714 = _storage._copy_722c8d56560652(value_713, False)
                                                                value_715 = _Cell(value_714)
                                                                value_716 = _Vector([value_712, value_715], 2)
                                                                local_t2p_l32567_7593c0c94e_716 = _roots.bind(_Cell(value_716))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_718 = _roots.keep(local_t2p_l32567_7593c0c94e_716)
                                                            value_719 = value_718
                                                        value_720 = _Cell(value_719)
                                                        _stmt_stack[-1].append(value_720)
                                                        value_721 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_706, value_709, value_720)
                                                        _stmt_stack[-1].append(value_721)
                                                        value_722 = value_721
                                                    value_723 = value_681.capacity
                                                    try:
                                                        value_681.cells.append(_Cell(value_722))
                                                        value_724 = len(value_681.cells)
                                                        value_681.capacity = value_723 if value_724 <= value_723 else max(value_724, max(1, value_723 * 2))
                                                        if value_681.capacity != value_723:
                                                            value_681.owner = object()
                                                    except (MemoryError, OverflowError):
                                                        raise PortableFault(1, None)
                                                with _roots.heap.statement_context:
                                                    value_725 = local_t2p_l32560_9f9158a882_625
                                                    value_726 = _storage._copy_722c8d56560652(value_725, False)
                                                    _stmt_stack[-1].append(value_726)
                                                    value_727 = _Cell(value_726)
                                                    _stmt_stack[-1].append(value_727)
                                                    value_728 = _Cell("children")
                                                    _stmt_stack[-1].append(value_728)
                                                    value_729 = local_t2p_l32561_54bc2a4e32_679
                                                    if 0 < 0 or 0 >= len(value_729.cells):
                                                        raise PortableFault(1, None)
                                                    value_730 = value_729.cells[0].get()
                                                    _stmt_stack[-1].append(value_730)
                                                    value_731 = _storage._copy_722c8d56560652(value_730, False)
                                                    _stmt_stack[-1].append(value_731)
                                                    value_732 = _Cell(value_731)
                                                    _stmt_stack[-1].append(value_732)
                                                    value_733 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_727, value_728, value_732)
                                                value_734 = local_t2p_l32558_82c3415ed8_620
                                                value_735 = _storage._copy_722c8d56560652(value_734, False)
                                                _stmt_stack[-1].append(value_735)
                                                value_736 = _Cell(value_735)
                                                _stmt_stack[-1].append(value_736)
                                                value_737 = local_t2p_l32557_037662e81b_614
                                                value_738 = _storage._copy_722c8d56560652(value_737, False)
                                                _stmt_stack[-1].append(value_738)
                                                value_739 = _Cell(value_738)
                                                _stmt_stack[-1].append(value_739)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_740 = local_t2p_l32559_bf89fcb8da_623
                                                        value_741 = _storage._copy_722c8d56560652(value_740, False)
                                                        value_742 = _Cell(value_741)
                                                        value_743 = local_t2p_l32560_9f9158a882_625
                                                        value_744 = _storage._copy_722c8d56560652(value_743, False)
                                                        value_745 = _Cell(value_744)
                                                        value_746 = _Vector([value_742, value_745], 2)
                                                        local_t2p_l32568_c1a44f875a_746 = _roots.bind(_Cell(value_746))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_748 = _roots.keep(local_t2p_l32568_c1a44f875a_746)
                                                    value_749 = value_748
                                                value_750 = _Cell(value_749)
                                                _stmt_stack[-1].append(value_750)
                                                value_751 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_736, value_739, value_750)
                                                _stmt_stack[-1].append(value_751)
                                                value_752 = value_751
                                            return value_752
                                        value_753 = _roots.keep(value_609())
                                        value_608 = value_753
                                    else:
                                        def value_754():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_755 = local_t2p_l32503_b4e337272c_20.get()
                                                    _stmt_stack[-1].append(value_755)
                                                    value_756 = _storage._copy_722c8d56560652(value_755, False)
                                                    _stmt_stack[-1].append(value_756)
                                                    value_757 = _Cell(value_756)
                                                    _stmt_stack[-1].append(value_757)
                                                    value_758 = _Cell("undefined")
                                                    _stmt_stack[-1].append(value_758)
                                                    value_759 = _Cell(True)
                                                    _stmt_stack[-1].append(value_759)
                                                    value_760 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_758, value_759)
                                                    _stmt_stack[-1].append(value_760)
                                                    value_761 = _Cell(value_760)
                                                    _stmt_stack[-1].append(value_761)
                                                    value_762 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_757, value_761)
                                                    value_763 = not (value_762)
                                                    value_764 = value_763
                                                    value_765 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_764,))
                                                    _stmt_stack[-1].append(value_765)
                                                    local_t2p_l32569_4ec2591170_765 = value_765
                                                    _roots.scopes[-1].append(local_t2p_l32569_4ec2591170_765)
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
                                                value_767 = local_t2p_l32569_4ec2591170_765
                                                value_768 = _storage._copy_722c8d56560652(value_767, False)
                                                _stmt_stack[-1].append(value_768)
                                                value_769 = _Cell(value_768)
                                                _stmt_stack[-1].append(value_769)
                                                value_770 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_769)
                                                if value_770:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_772 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                                                            _stmt_stack[-1].append(value_772)
                                                            value_773 = _Cell(value_772)
                                                            _stmt_stack[-1].append(value_773)
                                                            value_774 = _Cell("__moduleExports")
                                                            _stmt_stack[-1].append(value_774)
                                                            value_775 = _Cell("__moduleExports")
                                                            _stmt_stack[-1].append(value_775)
                                                            value_776 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_773, value_774, value_775)
                                                            _stmt_stack[-1].append(value_776)
                                                            local_t2p_l32570_e52bc38dd4_776 = value_776
                                                            _roots.scopes[-1].append(local_t2p_l32570_e52bc38dd4_776)
                                                        with _roots.heap.statement_context:
                                                            value_778 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                                                            _stmt_stack[-1].append(value_778)
                                                            value_779 = _Cell(value_778)
                                                            _stmt_stack[-1].append(value_779)
                                                            value_780 = _Cell("jsx")
                                                            _stmt_stack[-1].append(value_780)
                                                            value_781 = _Cell("react/jsx-runtime")
                                                            _stmt_stack[-1].append(value_781)
                                                            value_782 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_779, value_780, value_781)
                                                            _stmt_stack[-1].append(value_782)
                                                            local_t2p_l32571_955fe43a43_782 = value_782
                                                            _roots.scopes[-1].append(local_t2p_l32571_955fe43a43_782)
                                                        try:
                                                            value_784 = "span"
                                                            value_785 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_784,))
                                                            local_t2p_l32572_0308d11c95_785 = value_785
                                                            _roots.scopes[-1].append(local_t2p_l32572_0308d11c95_785)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_787 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                                            _stmt_stack[-1].append(value_787)
                                                            local_t2p_l32573_4ebb9d5ae0_787 = value_787
                                                            _roots.scopes[-1].append(local_t2p_l32573_4ebb9d5ae0_787)
                                                        with _roots.heap.statement_context:
                                                            value_789 = local_t2p_l32573_4ebb9d5ae0_787
                                                            value_790 = _storage._copy_722c8d56560652(value_789, False)
                                                            _stmt_stack[-1].append(value_790)
                                                            value_791 = _Cell(value_790)
                                                            _stmt_stack[-1].append(value_791)
                                                            value_792 = _Cell("className")
                                                            _stmt_stack[-1].append(value_792)
                                                            value_793 = state.global_t2p_css_b69782da2bf1814a0d6ce035fbfeb634_6c0f3924cb.get()
                                                            _stmt_stack[-1].append(value_793)
                                                            value_794 = _Cell(value_793)
                                                            _stmt_stack[-1].append(value_794)
                                                            value_795 = _Cell("default")
                                                            _stmt_stack[-1].append(value_795)
                                                            value_796 = _Cell("css")
                                                            _stmt_stack[-1].append(value_796)
                                                            value_797 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_794, value_795, value_796)
                                                            _stmt_stack[-1].append(value_797)
                                                            value_798 = _Cell(value_797)
                                                            _stmt_stack[-1].append(value_798)
                                                            value_799 = _Cell("icon")
                                                            _stmt_stack[-1].append(value_799)
                                                            value_800 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_798, value_799)
                                                            _stmt_stack[-1].append(value_800)
                                                            value_801 = _Cell(value_800)
                                                            _stmt_stack[-1].append(value_801)
                                                            value_802 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_791, value_792, value_801)
                                                        with _roots.heap.statement_context:
                                                            value_803 = local_t2p_l32573_4ebb9d5ae0_787
                                                            value_804 = _storage._copy_722c8d56560652(value_803, False)
                                                            _stmt_stack[-1].append(value_804)
                                                            value_805 = _Cell(value_804)
                                                            _stmt_stack[-1].append(value_805)
                                                            value_806 = _Cell("aria-hidden")
                                                            _stmt_stack[-1].append(value_806)
                                                            value_807 = True
                                                            value_808 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_807,))
                                                            _stmt_stack[-1].append(value_808)
                                                            value_809 = _Cell(value_808)
                                                            _stmt_stack[-1].append(value_809)
                                                            value_810 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_805, value_806, value_809)
                                                        try:
                                                            value_811 = _Vector([], 0)
                                                            local_t2p_l32574_e565d26718_811 = value_811
                                                            _roots.scopes[-1].append(local_t2p_l32574_e565d26718_811)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_813 = local_t2p_l32574_e565d26718_811
                                                            value_814 = local_t2p_l32503_b4e337272c_20.get()
                                                            _stmt_stack[-1].append(value_814)
                                                            value_815 = _storage._copy_722c8d56560652(value_814, False)
                                                            _stmt_stack[-1].append(value_815)
                                                            value_816 = value_813.capacity
                                                            try:
                                                                value_813.cells.append(_Cell(value_815))
                                                                value_817 = len(value_813.cells)
                                                                value_813.capacity = value_816 if value_817 <= value_816 else max(value_817, max(1, value_816 * 2))
                                                                if value_813.capacity != value_816:
                                                                    value_813.owner = object()
                                                            except (MemoryError, OverflowError):
                                                                raise PortableFault(1, None)
                                                        with _roots.heap.statement_context:
                                                            value_818 = local_t2p_l32573_4ebb9d5ae0_787
                                                            value_819 = _storage._copy_722c8d56560652(value_818, False)
                                                            _stmt_stack[-1].append(value_819)
                                                            value_820 = _Cell(value_819)
                                                            _stmt_stack[-1].append(value_820)
                                                            value_821 = _Cell("children")
                                                            _stmt_stack[-1].append(value_821)
                                                            value_822 = local_t2p_l32574_e565d26718_811
                                                            if 0 < 0 or 0 >= len(value_822.cells):
                                                                raise PortableFault(1, None)
                                                            value_823 = value_822.cells[0].get()
                                                            _stmt_stack[-1].append(value_823)
                                                            value_824 = _storage._copy_722c8d56560652(value_823, False)
                                                            _stmt_stack[-1].append(value_824)
                                                            value_825 = _Cell(value_824)
                                                            _stmt_stack[-1].append(value_825)
                                                            value_826 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_820, value_821, value_825)
                                                        value_827 = local_t2p_l32571_955fe43a43_782
                                                        value_828 = _storage._copy_722c8d56560652(value_827, False)
                                                        _stmt_stack[-1].append(value_828)
                                                        value_829 = _Cell(value_828)
                                                        _stmt_stack[-1].append(value_829)
                                                        value_830 = local_t2p_l32570_e52bc38dd4_776
                                                        value_831 = _storage._copy_722c8d56560652(value_830, False)
                                                        _stmt_stack[-1].append(value_831)
                                                        value_832 = _Cell(value_831)
                                                        _stmt_stack[-1].append(value_832)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_833 = local_t2p_l32572_0308d11c95_785
                                                                value_834 = _storage._copy_722c8d56560652(value_833, False)
                                                                value_835 = _Cell(value_834)
                                                                value_836 = local_t2p_l32573_4ebb9d5ae0_787
                                                                value_837 = _storage._copy_722c8d56560652(value_836, False)
                                                                value_838 = _Cell(value_837)
                                                                value_839 = _Vector([value_835, value_838], 2)
                                                                local_t2p_l32575_a5f4e0e8ac_839 = _roots.bind(_Cell(value_839))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_841 = _roots.keep(local_t2p_l32575_a5f4e0e8ac_839)
                                                            value_842 = value_841
                                                        value_843 = _Cell(value_842)
                                                        _stmt_stack[-1].append(value_843)
                                                        value_844 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_829, value_832, value_843)
                                                        _stmt_stack[-1].append(value_844)
                                                        value_845 = value_844
                                                    value_771 = value_845
                                                else:
                                                    value_846 = local_t2p_l32569_4ec2591170_765
                                                    value_847 = _storage._copy_722c8d56560652(value_846, False)
                                                    _stmt_stack[-1].append(value_847)
                                                    value_771 = value_847
                                                value_848 = _roots.keep(value_771)
                                            return value_848
                                        value_849 = _roots.keep(value_754())
                                        value_608 = value_849
                                    value_850 = value_596.capacity
                                    try:
                                        value_596.cells.append(_Cell(value_608))
                                        value_851 = len(value_596.cells)
                                        value_596.capacity = value_850 if value_851 <= value_850 else max(value_851, max(1, value_850 * 2))
                                        if value_596.capacity != value_850:
                                            value_596.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                                _stmt_stack.append([])
                                try:
                                    value_852 = _roots.keep(local_t2p_l32556_460ae2bfc6_590)
                                    value_853 = _Cell(value_852)
                                    _stmt_stack[-1].append(value_853)
                                    value_854 = _Cell("\n      ")
                                    _stmt_stack[-1].append(value_854)
                                    value_855 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAppendText_7406____1660082526(state, value_853, value_854)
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
                                with _roots.heap.statement_context:
                                    value_856 = local_t2p_l32556_460ae2bfc6_590.get()
                                    _stmt_stack[-1].append(value_856)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_857 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                                            _stmt_stack[-1].append(value_857)
                                            value_858 = _Cell(value_857)
                                            _stmt_stack[-1].append(value_858)
                                            value_859 = _Cell("__moduleExports")
                                            _stmt_stack[-1].append(value_859)
                                            value_860 = _Cell("__moduleExports")
                                            _stmt_stack[-1].append(value_860)
                                            value_861 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_858, value_859, value_860)
                                            _stmt_stack[-1].append(value_861)
                                            local_t2p_l32576_36c6af8a22_861 = value_861
                                            _roots.scopes[-1].append(local_t2p_l32576_36c6af8a22_861)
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
                                            value_863 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                                            _stmt_stack[-1].append(value_863)
                                            value_864 = _Cell(value_863)
                                            _stmt_stack[-1].append(value_864)
                                            value_865 = _Cell("jsxs")
                                            _stmt_stack[-1].append(value_865)
                                            value_866 = _Cell("react/jsx-runtime")
                                            _stmt_stack[-1].append(value_866)
                                            value_867 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_864, value_865, value_866)
                                            _stmt_stack[-1].append(value_867)
                                            local_t2p_l32577_bb50357677_867 = value_867
                                            _roots.scopes[-1].append(local_t2p_l32577_bb50357677_867)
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
                                            value_869 = "span"
                                            value_870 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_869,))
                                            local_t2p_l32578_01069d097c_870 = _roots.bind(_Cell(value_870))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_872 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                            _stmt_stack[-1].append(value_872)
                                            local_t2p_l32579_f92c944a38_872 = _roots.bind(_Cell(value_872))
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
                                            value_874 = local_t2p_l32579_f92c944a38_872.get()
                                            _stmt_stack[-1].append(value_874)
                                            value_875 = _storage._copy_722c8d56560652(value_874, False)
                                            _stmt_stack[-1].append(value_875)
                                            value_876 = _Cell(value_875)
                                            _stmt_stack[-1].append(value_876)
                                            value_877 = _Cell("className")
                                            _stmt_stack[-1].append(value_877)
                                            value_878 = state.global_t2p_css_b69782da2bf1814a0d6ce035fbfeb634_6c0f3924cb.get()
                                            _stmt_stack[-1].append(value_878)
                                            value_879 = _Cell(value_878)
                                            _stmt_stack[-1].append(value_879)
                                            value_880 = _Cell("default")
                                            _stmt_stack[-1].append(value_880)
                                            value_881 = _Cell("css")
                                            _stmt_stack[-1].append(value_881)
                                            value_882 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_879, value_880, value_881)
                                            _stmt_stack[-1].append(value_882)
                                            value_883 = _Cell(value_882)
                                            _stmt_stack[-1].append(value_883)
                                            value_884 = _Cell("text")
                                            _stmt_stack[-1].append(value_884)
                                            value_885 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_883, value_884)
                                            _stmt_stack[-1].append(value_885)
                                            value_886 = _Cell(value_885)
                                            _stmt_stack[-1].append(value_886)
                                            value_887 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_876, value_877, value_886)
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
                                            value_888 = _Vector([], 0)
                                            local_t2p_l32580_67c288b5c0_888 = _roots.bind(_Cell(value_888))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_890 = _roots.keep(local_t2p_l32580_67c288b5c0_888)
                                            value_891 = _Cell(value_890)
                                            _stmt_stack[-1].append(value_891)
                                            value_892 = _Cell("\n        ")
                                            _stmt_stack[-1].append(value_892)
                                            value_893 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAppendText_7406____1660082526(state, value_891, value_892)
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
                                            value_894 = local_t2p_l32580_67c288b5c0_888.get()
                                            _stmt_stack[-1].append(value_894)
                                            value_895 = local_t2p_l32502_10caa7f7b2_14
                                            value_896 = _storage._copy_722c8d56560652(value_895, False)
                                            _stmt_stack[-1].append(value_896)
                                            value_897 = value_894.capacity
                                            try:
                                                value_894.cells.append(_Cell(value_896))
                                                value_898 = len(value_894.cells)
                                                value_894.capacity = value_897 if value_898 <= value_897 else max(value_898, max(1, value_897 * 2))
                                                if value_894.capacity != value_897:
                                                    value_894.owner = object()
                                            except (MemoryError, OverflowError):
                                                raise PortableFault(1, None)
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
                                            value_899 = _roots.keep(local_t2p_l32580_67c288b5c0_888)
                                            value_900 = _Cell(value_899)
                                            _stmt_stack[-1].append(value_900)
                                            value_901 = _Cell("\n        ")
                                            _stmt_stack[-1].append(value_901)
                                            value_902 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAppendText_7406____1660082526(state, value_900, value_901)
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
                                        with _roots.heap.statement_context:
                                            value_903 = local_t2p_l32580_67c288b5c0_888.get()
                                            _stmt_stack[-1].append(value_903)
                                            def value_904():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_905 = local_t2p_l32508_6fe8d6cddd_57.get()
                                                        value_906 = _storage._copy_722c8d56560652(value_905, False)
                                                        local_t2p_l32581_86919d6271_906 = value_906
                                                        _roots.scopes[-1].append(local_t2p_l32581_86919d6271_906)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_908 = local_t2p_l32581_86919d6271_906
                                                    value_909 = _storage._read_tag_722c8d56560652(value_908, _roots.operands[-1])
                                                    value_910 = value_909 == 0
                                                    value_911 = value_910
                                                    if not value_910:
                                                        value_912 = local_t2p_l32581_86919d6271_906
                                                        value_913 = _storage._read_tag_722c8d56560652(value_912, _roots.operands[-1])
                                                        value_914 = value_913 == 1
                                                        value_911 = value_914
                                                    if value_911:
                                                        value_916 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_916)
                                                        value_915 = value_916
                                                    else:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_917 = local_t2p_l32581_86919d6271_906
                                                                value_918 = _storage._copy_722c8d56560652(value_917, False)
                                                                local_t2p_l32582_37c2c9c705_918 = value_918
                                                                _roots.scopes[-1].append(local_t2p_l32582_37c2c9c705_918)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_920 = local_t2p_l32582_37c2c9c705_918
                                                                value_921 = _storage._copy_722c8d56560652(value_920, False)
                                                                _stmt_stack[-1].append(value_921)
                                                                value_922 = _Cell(value_921)
                                                                _stmt_stack[-1].append(value_922)
                                                                value_923 = "map"
                                                                value_924 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_923,))
                                                                _stmt_stack[-1].append(value_924)
                                                                value_925 = _Cell(value_924)
                                                                _stmt_stack[-1].append(value_925)
                                                                value_926 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_922, value_925)
                                                                _stmt_stack[-1].append(value_926)
                                                                local_t2p_l32583_93b3fb139a_926 = value_926
                                                                _roots.scopes[-1].append(local_t2p_l32583_93b3fb139a_926)
                                                            with _roots.heap.statement_context:
                                                                value_928 = local_t2p_l32582_37c2c9c705_918
                                                                value_929 = _storage._copy_722c8d56560652(value_928, False)
                                                                _stmt_stack[-1].append(value_929)
                                                                value_930 = _Cell(value_929)
                                                                _stmt_stack[-1].append(value_930)
                                                                value_931 = local_t2p_l32583_93b3fb139a_926
                                                                value_932 = _storage._copy_722c8d56560652(value_931, False)
                                                                _stmt_stack[-1].append(value_932)
                                                                value_933 = _Cell(value_932)
                                                                _stmt_stack[-1].append(value_933)
                                                                value_934 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_930, value_933)
                                                                _stmt_stack[-1].append(value_934)
                                                                local_t2p_l32584_ce99795ad5_934 = value_934
                                                                _roots.scopes[-1].append(local_t2p_l32584_ce99795ad5_934)
                                                            value_936 = local_t2p_l32584_ce99795ad5_934
                                                            value_937 = _storage._copy_722c8d56560652(value_936, False)
                                                            _stmt_stack[-1].append(value_937)
                                                            value_938 = _Cell(value_937)
                                                            _stmt_stack[-1].append(value_938)
                                                            value_939 = local_t2p_l32582_37c2c9c705_918
                                                            value_940 = _storage._copy_722c8d56560652(value_939, False)
                                                            _stmt_stack[-1].append(value_940)
                                                            value_941 = _Cell(value_940)
                                                            _stmt_stack[-1].append(value_941)
                                                            value_942 = local_t2p_l32583_93b3fb139a_926
                                                            value_943 = _storage._copy_722c8d56560652(value_942, False)
                                                            _stmt_stack[-1].append(value_943)
                                                            value_944 = _Cell(value_943)
                                                            _stmt_stack[-1].append(value_944)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_945 = _Cell("")
                                                                    _stmt_stack[-1].append(value_945)
                                                                    value_946 = _Cell(1.0)
                                                                    _stmt_stack[-1].append(value_946)
                                                                    value_947 = _Cell("")
                                                                    _stmt_stack[-1].append(value_947)
                                                                    value_948 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_948)
                                                                    value_949 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_949)
                                                                    def value_950():
                                                                        def invoke(argument0, argument1, argument2, argument3):
                                                                            return fn_packages_client_ui_primitives_src_client_3544bd0df2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                        def clone():
                                                                            return value_950()
                                                                        return _Function(fn_packages_client_ui_primitives_src_client_3544bd0df2, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_3544bd0df2), (state, ))
                                                                    value_951 = _roots.keep(value_950())
                                                                    value_952 = _Cell(value_951)
                                                                    _stmt_stack[-1].append(value_952)
                                                                    value_953 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_945, value_946, value_947, value_948, value_949, value_952)
                                                                    _stmt_stack[-1].append(value_953)
                                                                    value_954 = _Cell(value_953)
                                                                    _stmt_stack[-1].append(value_954)
                                                                    value_955 = _roots.keep(_Vector([value_954], 1))
                                                                    local_t2p_l32585_9469cd6841_955 = _roots.bind(_Cell(value_955))
                                                                value_957 = _roots.keep(local_t2p_l32585_9469cd6841_955)
                                                                value_958 = value_957
                                                            value_959 = _Cell(value_958)
                                                            _stmt_stack[-1].append(value_959)
                                                            value_960 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_938, value_941, value_944, value_959)
                                                            _stmt_stack[-1].append(value_960)
                                                            value_961 = value_960
                                                        value_915 = value_961
                                                    value_962 = _roots.keep(value_915)
                                                return value_962
                                            value_963 = _roots.keep(value_904())
                                            value_964 = value_903.capacity
                                            try:
                                                value_903.cells.append(_Cell(value_963))
                                                value_965 = len(value_903.cells)
                                                value_903.capacity = value_964 if value_965 <= value_964 else max(value_965, max(1, value_964 * 2))
                                                if value_903.capacity != value_964:
                                                    value_903.owner = object()
                                            except (MemoryError, OverflowError):
                                                raise PortableFault(1, None)
                                        _stmt_stack.append([])
                                        try:
                                            value_966 = _roots.keep(local_t2p_l32580_67c288b5c0_888)
                                            value_967 = _Cell(value_966)
                                            _stmt_stack[-1].append(value_967)
                                            value_968 = _Cell("\n      ")
                                            _stmt_stack[-1].append(value_968)
                                            value_969 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAppendText_7406____1660082526(state, value_967, value_968)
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
                                            value_970 = local_t2p_l32579_f92c944a38_872.get()
                                            _stmt_stack[-1].append(value_970)
                                            value_971 = _storage._copy_722c8d56560652(value_970, False)
                                            _stmt_stack[-1].append(value_971)
                                            value_972 = _Cell(value_971)
                                            _stmt_stack[-1].append(value_972)
                                            value_973 = _Cell("children")
                                            _stmt_stack[-1].append(value_973)
                                            value_974 = _roots.keep(local_t2p_l32580_67c288b5c0_888)
                                            value_975 = _Cell(value_974)
                                            _stmt_stack[-1].append(value_975)
                                            value_976 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_975)
                                            _stmt_stack[-1].append(value_976)
                                            value_977 = _Cell(value_976)
                                            _stmt_stack[-1].append(value_977)
                                            value_978 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_972, value_973, value_977)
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
                                        value_979 = local_t2p_l32577_bb50357677_867
                                        value_980 = _storage._copy_722c8d56560652(value_979, False)
                                        _stmt_stack[-1].append(value_980)
                                        value_981 = _Cell(value_980)
                                        _stmt_stack[-1].append(value_981)
                                        value_982 = local_t2p_l32576_36c6af8a22_861
                                        value_983 = _storage._copy_722c8d56560652(value_982, False)
                                        _stmt_stack[-1].append(value_983)
                                        value_984 = _Cell(value_983)
                                        _stmt_stack[-1].append(value_984)
                                        def value_985():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_986 = local_t2p_l32578_01069d097c_870.get()
                                                    value_987 = _storage._copy_722c8d56560652(value_986, False)
                                                    value_988 = _Cell(value_987)
                                                    value_989 = local_t2p_l32579_f92c944a38_872.get()
                                                    value_990 = _storage._copy_722c8d56560652(value_989, False)
                                                    value_991 = _Cell(value_990)
                                                    value_992 = _Vector([value_988, value_991], 2)
                                                    local_t2p_l32586_e9b4f3b6a8_992 = _roots.bind(_Cell(value_992))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_994 = _roots.keep(local_t2p_l32586_e9b4f3b6a8_992)
                                                value_995 = value_994
                                            return value_995
                                        value_996 = _roots.keep(value_985())
                                        value_997 = _Cell(value_996)
                                        _stmt_stack[-1].append(value_997)
                                        value_998 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_981, value_984, value_997)
                                        _stmt_stack[-1].append(value_998)
                                        value_999 = value_998
                                    value_1000 = value_856.capacity
                                    try:
                                        value_856.cells.append(_Cell(value_999))
                                        value_1001 = len(value_856.cells)
                                        value_856.capacity = value_1000 if value_1001 <= value_1000 else max(value_1001, max(1, value_1000 * 2))
                                        if value_856.capacity != value_1000:
                                            value_856.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                                _stmt_stack.append([])
                                try:
                                    value_1002 = _roots.keep(local_t2p_l32556_460ae2bfc6_590)
                                    value_1003 = _Cell(value_1002)
                                    _stmt_stack[-1].append(value_1003)
                                    value_1004 = _Cell("\n    ")
                                    _stmt_stack[-1].append(value_1004)
                                    value_1005 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAppendText_7406____1660082526(state, value_1003, value_1004)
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
                                    value_1006 = local_t2p_l32551_5d9c53b453_478
                                    value_1007 = _storage._copy_722c8d56560652(value_1006, False)
                                    _stmt_stack[-1].append(value_1007)
                                    value_1008 = _Cell(value_1007)
                                    _stmt_stack[-1].append(value_1008)
                                    value_1009 = _Cell("children")
                                    _stmt_stack[-1].append(value_1009)
                                    value_1010 = _roots.keep(local_t2p_l32556_460ae2bfc6_590)
                                    value_1011 = _Cell(value_1010)
                                    _stmt_stack[-1].append(value_1011)
                                    value_1012 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_1011)
                                    _stmt_stack[-1].append(value_1012)
                                    value_1013 = _Cell(value_1012)
                                    _stmt_stack[-1].append(value_1013)
                                    value_1014 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_1008, value_1009, value_1013)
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
                                value_1015 = local_t2p_l32549_58b0687a3a_473
                                value_1016 = _storage._copy_722c8d56560652(value_1015, False)
                                _stmt_stack[-1].append(value_1016)
                                value_1017 = _Cell(value_1016)
                                _stmt_stack[-1].append(value_1017)
                                value_1018 = local_t2p_l32548_3bb3376c34_467
                                value_1019 = _storage._copy_722c8d56560652(value_1018, False)
                                _stmt_stack[-1].append(value_1019)
                                value_1020 = _Cell(value_1019)
                                _stmt_stack[-1].append(value_1020)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1021 = local_t2p_l32550_a6c4911d17_476
                                        value_1022 = _storage._copy_722c8d56560652(value_1021, False)
                                        value_1023 = _Cell(value_1022)
                                        value_1024 = local_t2p_l32551_5d9c53b453_478
                                        value_1025 = _storage._copy_722c8d56560652(value_1024, False)
                                        value_1026 = _Cell(value_1025)
                                        value_1027 = _Vector([value_1023, value_1026], 2)
                                        local_t2p_l32587_9a78eb769d_1027 = _roots.bind(_Cell(value_1027))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1029 = _roots.keep(local_t2p_l32587_9a78eb769d_1027)
                                    value_1030 = value_1029
                                value_1031 = _Cell(value_1030)
                                _stmt_stack[-1].append(value_1031)
                                value_1032 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_1017, value_1020, value_1031)
                                _stmt_stack[-1].append(value_1032)
                                value_1033 = value_1032
                            value_1034 = _Cell(value_1033)
                            _stmt_stack[-1].append(value_1034)
                            value_1035 = _Cell("document")
                            _stmt_stack[-1].append(value_1035)
                            value_1036 = _Cell(True)
                            _stmt_stack[-1].append(value_1036)
                            value_1037 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_1035, value_1036)
                            _stmt_stack[-1].append(value_1037)
                            value_1038 = _Cell(value_1037)
                            _stmt_stack[-1].append(value_1038)
                            value_1039 = _Cell("body")
                            _stmt_stack[-1].append(value_1039)
                            value_1040 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1038, value_1039)
                            _stmt_stack[-1].append(value_1040)
                            value_1041 = _Cell(value_1040)
                            _stmt_stack[-1].append(value_1041)
                            value_1042 = _roots.keep(_Vector([value_1034, value_1041], 2))
                            local_t2p_l32588_8469795cc8_1042 = _roots.bind(_Cell(value_1042))
                        value_1044 = _roots.keep(local_t2p_l32588_8469795cc8_1042)
                        value_1045 = value_1044
                    value_1046 = _Cell(value_1045)
                    _stmt_stack[-1].append(value_1046)
                    value_1047 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_456, value_459, value_462, value_1046)
                    _stmt_stack[-1].append(value_1047)
                    value_1048 = value_1047
                raise _Return(value_1048)
            _stmt_stack.append([])
            try:
                value_1049 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1049)
                raise _Return(value_1049)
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

_linked_fn_packages_client_ui_primitives_src_client_869fbd8b29 = False
def fn_packages_client_ui_primitives_src_client_869fbd8b29(state) -> None:
    "Generated function: fn_packages_client_ui_primitives_src_client_869fbd8b29"
    global _linked_fn_packages_client_ui_primitives_src_client_869fbd8b29, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_869fbd8b29:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_869fbd8b29 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_packages_client_ui_primitives_src_client_bf44eb6dbf.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = 3000.0
                value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_3,))
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2, value_5)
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
                value_7 = state.global_packages_client_ui_primitives_src_client_ade57d79b1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = 1000.0
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_9,))
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_11)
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

_linked_fn_packages_client_ui_primitives_src_client_8e9dde490a = False
def fn_packages_client_ui_primitives_src_client_8e9dde490a(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_8e9dde490a"
    global _linked_fn_packages_client_ui_primitives_src_client_8e9dde490a, unit_327198920797, unit_54c15ed27d95, unit_8b300091eaac, unit_c0be01d7a087, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_8e9dde490a:
        from pcc_npm_react_dom.units import index_2930bff7b6 as unit_327198920797
        from pcc_npm_react.units import jsx_runtime_f863ed3915 as unit_54c15ed27d95
        from harness._translated.units.packages.client.ui_primitives.src.client import Toast_module_4dedd6c6e9 as unit_8b300091eaac
        from pcc_npm_react.units import index_10445c2f51 as unit_c0be01d7a087
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_8e9dde490a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                value_2 = _Cell(value_1)
                value_3 = state.global____npm_cache_packages_40d85676dee7ae0556_51b73e8781.get()
                value_4 = _Cell(value_3)
                value_5 = state.global____npm_cache_packages_6346c0473e77961102_a8319d08c5.get()
                value_6 = _Cell(value_5)
                value_7 = state.global_packages_client_ui_primitives_src_client_018722a065.get()
                value_8 = _Cell(value_7)
                value_9 = state.global_t2p_css_b69782da2bf1814a0d6ce035fbfeb634_6c0f3924cb.get()
                value_10 = _Cell(value_9)
                value_11 = _Vector([value_2, value_4, value_6, value_8, value_10], 5)
                local_t2p_l32589_5496de0995_11 = _roots.bind(_Cell(value_11))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_13 = local_t2p_l32589_5496de0995_11
                _roots.operands[0].append(value_13)
                return value_13
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_client_5197b66604 = False
def fn_packages_client_ui_primitives_src_client_5197b66604(state) -> None:
    "Generated function: fn_packages_client_ui_primitives_src_client_5197b66604"
    global _linked_fn_packages_client_ui_primitives_src_client_5197b66604, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_5197b66604:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_5197b66604 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_packages_client_ui_primitives_src_client_3fac3940d9.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_2)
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
                value_4 = state.global_packages_client_ui_primitives_src_client_3fac3940d9.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_5)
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
                value_7 = state.global_packages_client_ui_primitives_src_client_3fac3940d9.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_8)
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

_linked_fn_packages_client_ui_primitives_src_client_64fee64221 = False
def fn_packages_client_ui_primitives_src_client_64fee64221(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_64fee64221"
    global _linked_fn_packages_client_ui_primitives_src_client_64fee64221, unit_5f1acd6a945c
    if not _linked_fn_packages_client_ui_primitives_src_client_64fee64221:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_packages_client_ui_primitives_src_client_64fee64221 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("Toast")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global_packages_client_ui_primitives_src_client_3fac3940d9.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("Toast_2667")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_client_9a68bda1e5(state)
                    def clone():
                        return value_5()
                    return _Function(fn_packages_client_ui_primitives_src_client_9a68bda1e5, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_9a68bda1e5), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _roots.keep(_Vector([value_9], 1))
                local_t2p_l32590_5e0c9f4af0_10 = _roots.bind(_Cell(value_10))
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
                value_12 = local_t2p_l32590_5e0c9f4af0_10
                _roots.operands[0].append(value_12)
                return value_12
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_client_91328515db = False
def fn_packages_client_ui_primitives_src_client_91328515db(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_91328515db"
    global _linked_fn_packages_client_ui_primitives_src_client_91328515db, unit_5f1acd6a945c
    if not _linked_fn_packages_client_ui_primitives_src_client_91328515db:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_packages_client_ui_primitives_src_client_91328515db = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("jsx")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("react/jsx-runtime")
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_client_b7f657b67b(state)
                    def clone():
                        return value_3()
                    return _Function(fn_packages_client_ui_primitives_src_client_b7f657b67b, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_b7f657b67b), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_1, value_2, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("jsxs")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("react/jsx-runtime")
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_client_b7f657b67b(state)
                    def clone():
                        return value_10()
                    return _Function(fn_packages_client_ui_primitives_src_client_b7f657b67b, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_b7f657b67b), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_8, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("Fragment")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("react")
                _stmt_stack[-1].append(value_16)
                def value_17():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_client_a67c88b8e2(state)
                    def clone():
                        return value_17()
                    return _Function(fn_packages_client_ui_primitives_src_client_a67c88b8e2, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_a67c88b8e2), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_15, value_16, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("useEffect")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("react")
                _stmt_stack[-1].append(value_23)
                def value_24():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_client_a67c88b8e2(state)
                    def clone():
                        return value_24()
                    return _Function(fn_packages_client_ui_primitives_src_client_a67c88b8e2, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_a67c88b8e2), (state, ))
                value_25 = _roots.keep(value_24())
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_22, value_23, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("useLayoutEffect")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("react")
                _stmt_stack[-1].append(value_30)
                def value_31():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_client_a67c88b8e2(state)
                    def clone():
                        return value_31()
                    return _Function(fn_packages_client_ui_primitives_src_client_a67c88b8e2, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_a67c88b8e2), (state, ))
                value_32 = _roots.keep(value_31())
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_29, value_30, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("useRef")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("react")
                _stmt_stack[-1].append(value_37)
                def value_38():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_client_a67c88b8e2(state)
                    def clone():
                        return value_38()
                    return _Function(fn_packages_client_ui_primitives_src_client_a67c88b8e2, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_a67c88b8e2), (state, ))
                value_39 = _roots.keep(value_38())
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_36, value_37, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("useState")
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("react")
                _stmt_stack[-1].append(value_44)
                def value_45():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_client_a67c88b8e2(state)
                    def clone():
                        return value_45()
                    return _Function(fn_packages_client_ui_primitives_src_client_a67c88b8e2, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_a67c88b8e2), (state, ))
                value_46 = _roots.keep(value_45())
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_43, value_44, value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("createPortal")
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("react-dom")
                _stmt_stack[-1].append(value_51)
                def value_52():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_client_2863ffae26(state)
                    def clone():
                        return value_52()
                    return _Function(fn_packages_client_ui_primitives_src_client_2863ffae26, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_2863ffae26), (state, ))
                value_53 = _roots.keep(value_52())
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_50, value_51, value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("IconCheckCircleOutlineRegular")
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("./icons/index.tsx")
                _stmt_stack[-1].append(value_58)
                def value_59():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_client_4a73ce161c(state)
                    def clone():
                        return value_59()
                    return _Function(fn_packages_client_ui_primitives_src_client_4a73ce161c, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_4a73ce161c), (state, ))
                value_60 = _roots.keep(value_59())
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_57, value_58, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("default")
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell("./Toast.module.css")
                _stmt_stack[-1].append(value_65)
                def value_66():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_client_9dcc694cc8(state)
                    def clone():
                        return value_66()
                    return _Function(fn_packages_client_ui_primitives_src_client_9dcc694cc8, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_9dcc694cc8), (state, ))
                value_67 = _roots.keep(value_66())
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_64, value_65, value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = _roots.keep(_Vector([value_7, value_14, value_21, value_28, value_35, value_42, value_49, value_56, value_63, value_70], 10))
                local_t2p_l32591_d5f9e2c946_71 = _roots.bind(_Cell(value_71))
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
                value_73 = local_t2p_l32591_d5f9e2c946_71
                _roots.operands[0].append(value_73)
                return value_73
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_client_b7f657b67b = False
def fn_packages_client_ui_primitives_src_client_b7f657b67b(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_b7f657b67b"
    global _linked_fn_packages_client_ui_primitives_src_client_b7f657b67b, unit_54c15ed27d95
    if not _linked_fn_packages_client_ui_primitives_src_client_b7f657b67b:
        from pcc_npm_react.units import jsx_runtime_f863ed3915 as unit_54c15ed27d95
        _linked_fn_packages_client_ui_primitives_src_client_b7f657b67b = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_a67c88b8e2 = False
def fn_packages_client_ui_primitives_src_client_a67c88b8e2(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_a67c88b8e2"
    global _linked_fn_packages_client_ui_primitives_src_client_a67c88b8e2, unit_c0be01d7a087
    if not _linked_fn_packages_client_ui_primitives_src_client_a67c88b8e2:
        from pcc_npm_react.units import index_10445c2f51 as unit_c0be01d7a087
        _linked_fn_packages_client_ui_primitives_src_client_a67c88b8e2 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_40d85676dee7ae0556_51b73e8781.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_2863ffae26 = False
def fn_packages_client_ui_primitives_src_client_2863ffae26(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_2863ffae26"
    global _linked_fn_packages_client_ui_primitives_src_client_2863ffae26, unit_327198920797
    if not _linked_fn_packages_client_ui_primitives_src_client_2863ffae26:
        from pcc_npm_react_dom.units import index_2930bff7b6 as unit_327198920797
        _linked_fn_packages_client_ui_primitives_src_client_2863ffae26 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_6346c0473e77961102_a8319d08c5.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_4a73ce161c = False
def fn_packages_client_ui_primitives_src_client_4a73ce161c(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_4a73ce161c"
    global _linked_fn_packages_client_ui_primitives_src_client_4a73ce161c, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_4a73ce161c:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_4a73ce161c = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_018722a065.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_9dcc694cc8 = False
def fn_packages_client_ui_primitives_src_client_9dcc694cc8(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_9dcc694cc8"
    global _linked_fn_packages_client_ui_primitives_src_client_9dcc694cc8, unit_8b300091eaac
    if not _linked_fn_packages_client_ui_primitives_src_client_9dcc694cc8:
        from harness._translated.units.packages.client.ui_primitives.src.client import Toast_module_4dedd6c6e9 as unit_8b300091eaac
        _linked_fn_packages_client_ui_primitives_src_client_9dcc694cc8 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_t2p_css_b69782da2bf1814a0d6ce035fbfeb634_6c0f3924cb.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_431f53ca81 = False
def fn_packages_client_ui_primitives_src_client_431f53ca81(state, local_t2p_l32592_625830fd15_0, local_t2p_l32593_90ea582b6d_1, local_t2p_l32594_98ed7044b6_2, local_t2p_l32595_4abd1fcc4a_3, local_t2p_l32596_9b23287e48_4):
    "Generated function: fn_packages_client_ui_primitives_src_client_431f53ca81"
    global _linked_fn_packages_client_ui_primitives_src_client_431f53ca81, unit_4d89f1d7a209, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_431f53ca81:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_431f53ca81 = True
    with state._heap.frame(state, (local_t2p_l32592_625830fd15_0, local_t2p_l32593_90ea582b6d_1, local_t2p_l32594_98ed7044b6_2, local_t2p_l32595_4abd1fcc4a_3, local_t2p_l32596_9b23287e48_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l32593_90ea582b6d_1.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l32597_fc67ce0a6e_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l32597_fc67ce0a6e_8)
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
                        value_10 = "current"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        local_t2p_l32598_c01b90517a_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l32598_c01b90517a_11)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_13 = local_t2p_l32592_625830fd15_0.get()
                            value_14 = _storage._copy_722c8d56560652(value_13, False)
                            local_t2p_l32599_95df839f85_14 = value_14
                            _roots.scopes[-1].append(local_t2p_l32599_95df839f85_14)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_16 = local_t2p_l32597_fc67ce0a6e_8
                            value_17 = _storage._copy_722c8d56560652(value_16, False)
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = local_t2p_l32598_c01b90517a_11
                            value_20 = _storage._copy_722c8d56560652(value_19, False)
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l32599_95df839f85_14
                            value_23 = _storage._copy_722c8d56560652(value_22, False)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(True)
                            _stmt_stack[-1].append(value_25)
                            value_26 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_18, value_21, value_24, value_25)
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
                        value_27 = local_t2p_l32599_95df839f85_14
                        value_28 = _storage._copy_722c8d56560652(value_27, False)
                        _stmt_stack[-1].append(value_28)
                        value_29 = value_28
                    value_30 = _roots.keep(value_29)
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
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_31)
                return value_31
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_packages_client_ui_primitives_src_client_c45654d640(state, local_t2p_l32600_f174a02f50_0, local_t2p_l32601_2b74635625_1, local_t2p_l32602_8980e9d25d_2, local_t2p_l32603_2277e06ff2_3, local_t2p_l32604_127dd7c2c1_4, local_t2p_l32605_a09ff79719_5):
    "Generated function: fn_packages_client_ui_primitives_src_client_c45654d640"
    with state._heap.frame(state, (local_t2p_l32600_f174a02f50_0, local_t2p_l32601_2b74635625_1, local_t2p_l32602_8980e9d25d_2, local_t2p_l32603_2277e06ff2_3, local_t2p_l32604_127dd7c2c1_4, local_t2p_l32605_a09ff79719_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l32600_f174a02f50_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l32601_2b74635625_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l32605_a09ff79719_5.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l32602_8980e9d25d_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l32603_2277e06ff2_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = fn_packages_client_ui_primitives_src_client_431f53ca81(state, value_9, value_11, value_13, value_16, value_19)
                _stmt_stack[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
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

_linked_fn_packages_client_ui_primitives_src_client_f05ddb7327 = False
def fn_packages_client_ui_primitives_src_client_f05ddb7327(state, local_t2p_l32606_1960402bb1_0, local_t2p_l32607_f2db0000a1_1, local_t2p_l32608_a0f3b9fbae_2, local_t2p_l32609_487a3a7a6a_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_f05ddb7327"
    global _linked_fn_packages_client_ui_primitives_src_client_f05ddb7327, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_f05ddb7327:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_f05ddb7327 = True
    with state._heap.frame(state, (local_t2p_l32606_1960402bb1_0, local_t2p_l32607_f2db0000a1_1, local_t2p_l32608_a0f3b9fbae_2, local_t2p_l32609_487a3a7a6a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l32606_1960402bb1_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l32610_516769df49_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l32610_516769df49_7)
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
                        value_9 = local_t2p_l32610_516769df49_7
                        value_10 = _storage._copy_722c8d56560652(value_9, False)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "current"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l32611_acd4ab8b9c_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l32611_acd4ab8b9c_15)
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
                        value_17 = local_t2p_l32610_516769df49_7
                        value_18 = _storage._copy_722c8d56560652(value_17, False)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l32611_acd4ab8b9c_15
                        value_21 = _storage._copy_722c8d56560652(value_20, False)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_19, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l32612_da29e4131e_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l32612_da29e4131e_23)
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
                    value_25 = local_t2p_l32612_da29e4131e_23
                    value_26 = _storage._copy_722c8d56560652(value_25, False)
                    _stmt_stack[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l32610_516769df49_7
                    value_29 = _storage._copy_722c8d56560652(value_28, False)
                    _stmt_stack[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l32611_acd4ab8b9c_15
                    value_32 = _storage._copy_722c8d56560652(value_31, False)
                    _stmt_stack[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    with _roots.heap.scope_context:
                        try:
                            value_34 = _Vector([], 0)
                            local_t2p_l32613_d55069c7bf_34 = _roots.bind(_Cell(value_34))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l32613_d55069c7bf_34)
                        value_37 = value_36
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_27, value_30, value_33, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = value_39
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
                value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_41)
                return value_41
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_packages_client_ui_primitives_src_client_2a87683dd7(state, local_t2p_l32614_a24c463208_0, local_t2p_l32615_9fd54fa4df_1, local_t2p_l32616_507063aca5_2, local_t2p_l32617_e7704d8064_3, local_t2p_l32618_77b03cced7_4):
    "Generated function: fn_packages_client_ui_primitives_src_client_2a87683dd7"
    with state._heap.frame(state, (local_t2p_l32614_a24c463208_0, local_t2p_l32615_9fd54fa4df_1, local_t2p_l32616_507063aca5_2, local_t2p_l32617_e7704d8064_3, local_t2p_l32618_77b03cced7_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l32614_a24c463208_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l32618_77b03cced7_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l32615_9fd54fa4df_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l32616_507063aca5_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_packages_client_ui_primitives_src_client_f05ddb7327(state, value_7, value_9, value_12, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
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

_linked_fn_packages_client_ui_primitives_src_client_4a1eaf3c5b = False
def fn_packages_client_ui_primitives_src_client_4a1eaf3c5b(state, local_t2p_l32619_f93a9b233f_0, local_t2p_l32620_f17d3f6e99_1, local_t2p_l32621_5324ba9c13_2, local_t2p_l32622_d59f9a6e49_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_4a1eaf3c5b"
    global _linked_fn_packages_client_ui_primitives_src_client_4a1eaf3c5b, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_4a1eaf3c5b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_4a1eaf3c5b = True
    with state._heap.frame(state, (local_t2p_l32619_f93a9b233f_0, local_t2p_l32620_f17d3f6e99_1, local_t2p_l32621_5324ba9c13_2, local_t2p_l32622_d59f9a6e49_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("clearTimeout")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l32619_f93a9b233f_0.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _roots.keep(_Vector([value_14], 1))
                        local_t2p_l32623_5bf074b19c_15 = _roots.bind(_Cell(value_15))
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
                    value_17 = _roots.keep(local_t2p_l32623_5bf074b19c_15)
                    value_18 = value_17
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("clearTimeout")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(True)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_8, value_10, value_19, value_20, value_21)
                _stmt_stack[-1].append(value_22)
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
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_23)
                return value_23
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_packages_client_ui_primitives_src_client_4f525b2018(state, local_t2p_l32624_b3d38cac91_0, local_t2p_l32625_091fb3ef97_1, local_t2p_l32626_6118c4e205_2, local_t2p_l32627_9fa7ce69cb_3, local_t2p_l32628_73fd972f8c_4):
    "Generated function: fn_packages_client_ui_primitives_src_client_4f525b2018"
    with state._heap.frame(state, (local_t2p_l32624_b3d38cac91_0, local_t2p_l32625_091fb3ef97_1, local_t2p_l32626_6118c4e205_2, local_t2p_l32627_9fa7ce69cb_3, local_t2p_l32628_73fd972f8c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l32624_b3d38cac91_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l32628_73fd972f8c_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l32625_091fb3ef97_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l32626_6118c4e205_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_packages_client_ui_primitives_src_client_4a1eaf3c5b(state, value_7, value_9, value_12, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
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

_linked_fn_packages_client_ui_primitives_src_client_427080f7ac = False
def fn_packages_client_ui_primitives_src_client_427080f7ac(state, local_t2p_l32629_7a3f1ad04b_0, local_t2p_l32630_80f7b8fab2_1, local_t2p_l32631_3d5db03123_2, local_t2p_l32632_1fc9e0e336_3, local_t2p_l32633_e9e8534d77_4):
    "Generated function: fn_packages_client_ui_primitives_src_client_427080f7ac"
    global _linked_fn_packages_client_ui_primitives_src_client_427080f7ac, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_427080f7ac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_427080f7ac = True
    with state._heap.frame(state, (local_t2p_l32629_7a3f1ad04b_0, local_t2p_l32630_80f7b8fab2_1, local_t2p_l32631_3d5db03123_2, local_t2p_l32632_1fc9e0e336_3, local_t2p_l32633_e9e8534d77_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("timer")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l32634_228f66d1ed_8 = value_8
                _roots.scopes[-1].append(local_t2p_l32634_228f66d1ed_8)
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
                value_10 = local_t2p_l32634_228f66d1ed_8
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("setTimeout")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_18 = _Cell("")
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(0.0)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell("")
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(False)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(True)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l32630_80f7b8fab2_1.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        def value_25(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return fn_packages_client_ui_primitives_src_client_2a87683dd7(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_26 = capture0.get()
                                value_27 = _Cell(value_26)
                                return value_25(value_27)
                            return _Function(fn_packages_client_ui_primitives_src_client_2a87683dd7, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_2a87683dd7), (state, capture0,))
                        value_28 = _roots.keep(value_25(value_24))
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_18, value_19, value_20, value_21, value_22, value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l32629_7a3f1ad04b_0.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _storage._copy_722c8d56560652(value_32, False)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = state.global_packages_client_ui_primitives_src_client_ade57d79b1.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell("FADE_MS")
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_36, value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_34, value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _roots.keep(_Vector([value_31, value_41], 2))
                        local_t2p_l32635_28b208123f_42 = _roots.bind(_Cell(value_42))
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
                    value_44 = _roots.keep(local_t2p_l32635_28b208123f_42)
                    value_45 = value_44
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell("setTimeout")
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(True)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_15, value_17, value_46, value_47, value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_50)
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
                value_52 = _Cell("")
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(0.0)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell("")
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(False)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(True)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l32634_228f66d1ed_8
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                def value_59(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_packages_client_ui_primitives_src_client_4f525b2018(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_60 = capture0.get()
                        value_61 = _Cell(value_60)
                        return value_59(value_61)
                    return _Function(fn_packages_client_ui_primitives_src_client_4f525b2018, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_4f525b2018), (state, capture0,))
                value_62 = _roots.keep(value_59(value_58))
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_52, value_53, value_54, value_55, value_56, value_63)
                _stmt_stack[-1].append(value_64)
                _roots.operands[0].append(value_64)
                return value_64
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
                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_65)
                return value_65
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_packages_client_ui_primitives_src_client_99637c0af1(state, local_t2p_l32636_02d42b365f_0, local_t2p_l32637_0b3205a2b5_1, local_t2p_l32638_1b8827bb61_2, local_t2p_l32639_7db735be90_3, local_t2p_l32640_a61184bb86_4, local_t2p_l32641_72b4698cde_5):
    "Generated function: fn_packages_client_ui_primitives_src_client_99637c0af1"
    with state._heap.frame(state, (local_t2p_l32636_02d42b365f_0, local_t2p_l32637_0b3205a2b5_1, local_t2p_l32638_1b8827bb61_2, local_t2p_l32639_7db735be90_3, local_t2p_l32640_a61184bb86_4, local_t2p_l32641_72b4698cde_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l32636_02d42b365f_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l32637_0b3205a2b5_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l32641_72b4698cde_5.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l32638_1b8827bb61_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l32639_7db735be90_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = fn_packages_client_ui_primitives_src_client_427080f7ac(state, value_9, value_11, value_13, value_16, value_19)
                _stmt_stack[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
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

_linked_fn_packages_client_ui_primitives_src_client_205976d16c = False
def fn_packages_client_ui_primitives_src_client_205976d16c(state, local_t2p_l32642_5641f3efd3_0, local_t2p_l32643_b63fe1914b_1, local_t2p_l32644_5283d10961_2, local_t2p_l32645_5675855b61_3, local_t2p_l32646_a6a6e061c9_4):
    "Generated function: fn_packages_client_ui_primitives_src_client_205976d16c"
    global _linked_fn_packages_client_ui_primitives_src_client_205976d16c, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_205976d16c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_205976d16c = True
    with state._heap.frame(state, (local_t2p_l32642_5641f3efd3_0, local_t2p_l32643_b63fe1914b_1, local_t2p_l32644_5283d10961_2, local_t2p_l32645_5675855b61_3, local_t2p_l32646_a6a6e061c9_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("rect")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l32647_4ae0f2578d_8 = value_8
                _roots.scopes[-1].append(local_t2p_l32647_4ae0f2578d_8)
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
                value_10 = local_t2p_l32647_4ae0f2578d_8
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    try:
                        value_12 = local_t2p_l32642_5641f3efd3_0.get()
                        value_13 = _storage._copy_722c8d56560652(value_12, False)
                        local_t2p_l32648_4768ddc8d2_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l32648_4768ddc8d2_13)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l32648_4768ddc8d2_13
                        value_16 = _storage._copy_722c8d56560652(value_15, False)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = "getBoundingClientRect"
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_17, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l32649_c9f6e87a62_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l32649_c9f6e87a62_21)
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
                        value_23 = local_t2p_l32648_4768ddc8d2_13
                        value_24 = _storage._copy_722c8d56560652(value_23, False)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l32649_c9f6e87a62_21
                        value_27 = _storage._copy_722c8d56560652(value_26, False)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_25, value_28)
                        _stmt_stack[-1].append(value_29)
                        local_t2p_l32650_fa3e8254cc_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l32650_fa3e8254cc_29)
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
                    value_31 = local_t2p_l32650_fa3e8254cc_29
                    value_32 = _storage._copy_722c8d56560652(value_31, False)
                    _stmt_stack[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = local_t2p_l32648_4768ddc8d2_13
                    value_35 = _storage._copy_722c8d56560652(value_34, False)
                    _stmt_stack[-1].append(value_35)
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = local_t2p_l32649_c9f6e87a62_21
                    value_38 = _storage._copy_722c8d56560652(value_37, False)
                    _stmt_stack[-1].append(value_38)
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    with _roots.heap.scope_context:
                        try:
                            value_40 = _Vector([], 0)
                            local_t2p_l32651_ae40e9ab7e_40 = _roots.bind(_Cell(value_40))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_42 = _roots.keep(local_t2p_l32651_ae40e9ab7e_40)
                        value_43 = value_42
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_33, value_36, value_39, value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = value_45
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_47)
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
                value_49 = local_t2p_l32643_b63fe1914b_1.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_55 = local_t2p_l32647_4ae0f2578d_8
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell("left")
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_58, value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = local_t2p_l32647_4ae0f2578d_8
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell("width")
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_65, value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = 2.0
                        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_69,))
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDivide_370747____d7327569b1(state, value_68, value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_61, value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = _roots.keep(_Vector([value_75], 1))
                        local_t2p_l32652_fe27a21b4a_76 = _roots.bind(_Cell(value_76))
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
                    value_78 = _roots.keep(local_t2p_l32652_fe27a21b4a_76)
                    value_79 = value_78
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell("setLeft")
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(True)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_52, value_54, value_80, value_81, value_82)
                _stmt_stack[-1].append(value_83)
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
                value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_84)
                return value_84
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_packages_client_ui_primitives_src_client_92206c2ead(state, local_t2p_l32653_0034e7e7a6_0, local_t2p_l32654_5a3f22893b_1, local_t2p_l32655_c20944264d_2, local_t2p_l32656_df91c93fe9_3, local_t2p_l32657_b24a3405aa_4, local_t2p_l32658_fa79bd327d_5):
    "Generated function: fn_packages_client_ui_primitives_src_client_92206c2ead"
    with state._heap.frame(state, (local_t2p_l32653_0034e7e7a6_0, local_t2p_l32654_5a3f22893b_1, local_t2p_l32655_c20944264d_2, local_t2p_l32656_df91c93fe9_3, local_t2p_l32657_b24a3405aa_4, local_t2p_l32658_fa79bd327d_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l32653_0034e7e7a6_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l32654_5a3f22893b_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l32658_fa79bd327d_5.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l32655_c20944264d_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l32656_df91c93fe9_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = fn_packages_client_ui_primitives_src_client_205976d16c(state, value_9, value_11, value_13, value_16, value_19)
                _stmt_stack[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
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

_linked_fn_packages_client_ui_primitives_src_client_66c52a88b0 = False
def fn_packages_client_ui_primitives_src_client_66c52a88b0(state, local_t2p_l32659_7a90148976_0, local_t2p_l32660_d26a1d3a96_1, local_t2p_l32661_50812dfee5_2, local_t2p_l32662_baf6d18cdf_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_66c52a88b0"
    global _linked_fn_packages_client_ui_primitives_src_client_66c52a88b0, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_client_66c52a88b0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_client_66c52a88b0 = True
    with state._heap.frame(state, (local_t2p_l32659_7a90148976_0, local_t2p_l32660_d26a1d3a96_1, local_t2p_l32661_50812dfee5_2, local_t2p_l32662_baf6d18cdf_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = _Cell("window")
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(True)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_5, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l32663_421928dfcc_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l32663_421928dfcc_7)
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
                        value_9 = local_t2p_l32663_421928dfcc_7
                        value_10 = _storage._copy_722c8d56560652(value_9, False)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "removeEventListener"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l32664_5fcb7b3442_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l32664_5fcb7b3442_15)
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
                        value_17 = local_t2p_l32663_421928dfcc_7
                        value_18 = _storage._copy_722c8d56560652(value_17, False)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l32664_5fcb7b3442_15
                        value_21 = _storage._copy_722c8d56560652(value_20, False)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_19, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l32665_4a860febe0_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l32665_4a860febe0_23)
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
                    value_25 = local_t2p_l32665_4a860febe0_23
                    value_26 = _storage._copy_722c8d56560652(value_25, False)
                    _stmt_stack[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l32663_421928dfcc_7
                    value_29 = _storage._copy_722c8d56560652(value_28, False)
                    _stmt_stack[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l32664_5fcb7b3442_15
                    value_32 = _storage._copy_722c8d56560652(value_31, False)
                    _stmt_stack[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_34 = "resize"
                            value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = local_t2p_l32659_7a90148976_0.get()
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _roots.keep(_Vector([value_36, value_40], 2))
                            local_t2p_l32666_d9d545785c_41 = _roots.bind(_Cell(value_41))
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
                        value_43 = _roots.keep(local_t2p_l32666_d9d545785c_41)
                        value_44 = value_43
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_27, value_30, value_33, value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = value_46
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
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_48)
                return value_48
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_packages_client_ui_primitives_src_client_da8fa6dfdc(state, local_t2p_l32667_787a8c0fc3_0, local_t2p_l32668_cb9c5787ed_1, local_t2p_l32669_2718b1e947_2, local_t2p_l32670_ad3f299a37_3, local_t2p_l32671_c63acbc933_4):
    "Generated function: fn_packages_client_ui_primitives_src_client_da8fa6dfdc"
    with state._heap.frame(state, (local_t2p_l32667_787a8c0fc3_0, local_t2p_l32668_cb9c5787ed_1, local_t2p_l32669_2718b1e947_2, local_t2p_l32670_ad3f299a37_3, local_t2p_l32671_c63acbc933_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l32667_787a8c0fc3_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l32671_c63acbc933_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l32668_cb9c5787ed_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l32669_2718b1e947_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_packages_client_ui_primitives_src_client_66c52a88b0(state, value_7, value_9, value_12, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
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

_linked_fn_packages_client_ui_primitives_src_client_4b84188b15 = False
def fn_packages_client_ui_primitives_src_client_4b84188b15(state, local_t2p_l32672_f2e5c908ef_0, local_t2p_l32673_1893f7b120_1, local_t2p_l32674_33476a101a_2, local_t2p_l32675_c46cb4faeb_3, local_t2p_l32676_e1bd1aad3c_4):
    "Generated function: fn_packages_client_ui_primitives_src_client_4b84188b15"
    global _linked_fn_packages_client_ui_primitives_src_client_4b84188b15, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_4b84188b15:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_4b84188b15 = True
    with state._heap.frame(state, (local_t2p_l32672_f2e5c908ef_0, local_t2p_l32673_1893f7b120_1, local_t2p_l32674_33476a101a_2, local_t2p_l32675_c46cb4faeb_3, local_t2p_l32676_e1bd1aad3c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("measure")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l32677_f261fdc9d3_8 = value_8
                _roots.scopes[-1].append(local_t2p_l32677_f261fdc9d3_8)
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
                value_10 = local_t2p_l32672_f2e5c908ef_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_12, value_14)
                value_16 = value_15
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_18)
                if value_19:
                    try:
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_20)
                        return value_20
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
                value_21 = local_t2p_l32677_f261fdc9d3_8
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("measure")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(0.0)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(False)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(True)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l32672_f2e5c908ef_0.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _storage._copy_722c8d56560652(value_28, False)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l32673_1893f7b120_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                def value_33(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_packages_client_ui_primitives_src_client_92206c2ead(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_34 = capture0.get()
                        value_35 = _storage._copy_722c8d56560652(value_34, True)
                        value_36 = _Cell(value_35)
                        value_37 = capture1.get()
                        value_38 = _Cell(value_37)
                        return value_33(value_36, value_38)
                    return _Function(fn_packages_client_ui_primitives_src_client_92206c2ead, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_92206c2ead), (state, capture0, capture1,))
                value_39 = _roots.keep(value_33(value_30, value_32))
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_23, value_24, value_25, value_26, value_27, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_42)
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
                value_44 = local_t2p_l32677_f261fdc9d3_8
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                with _roots.heap.scope_context:
                    try:
                        value_50 = _Vector([], 0)
                        local_t2p_l32678_fa7d09d11c_50 = _roots.bind(_Cell(value_50))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_52 = _roots.keep(local_t2p_l32678_fa7d09d11c_50)
                    value_53 = value_52
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell("measure")
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(True)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_47, value_49, value_54, value_55, value_56)
                _stmt_stack[-1].append(value_57)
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
                        value_58 = _Cell("window")
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(True)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_58, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l32679_025bd9804a_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l32679_025bd9804a_60)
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
                        value_62 = local_t2p_l32679_025bd9804a_60
                        value_63 = _storage._copy_722c8d56560652(value_62, False)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = "addEventListener"
                        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_64, value_67)
                        _stmt_stack[-1].append(value_68)
                        local_t2p_l32680_27b981c0b9_68 = value_68
                        _roots.scopes[-1].append(local_t2p_l32680_27b981c0b9_68)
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
                        value_70 = local_t2p_l32679_025bd9804a_60
                        value_71 = _storage._copy_722c8d56560652(value_70, False)
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = local_t2p_l32680_27b981c0b9_68
                        value_74 = _storage._copy_722c8d56560652(value_73, False)
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_72, value_75)
                        _stmt_stack[-1].append(value_76)
                        local_t2p_l32681_f0f2cca4cf_76 = value_76
                        _roots.scopes[-1].append(local_t2p_l32681_f0f2cca4cf_76)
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
                    value_78 = local_t2p_l32681_f0f2cca4cf_76
                    value_79 = _storage._copy_722c8d56560652(value_78, False)
                    _stmt_stack[-1].append(value_79)
                    value_80 = _Cell(value_79)
                    _stmt_stack[-1].append(value_80)
                    value_81 = local_t2p_l32679_025bd9804a_60
                    value_82 = _storage._copy_722c8d56560652(value_81, False)
                    _stmt_stack[-1].append(value_82)
                    value_83 = _Cell(value_82)
                    _stmt_stack[-1].append(value_83)
                    value_84 = local_t2p_l32680_27b981c0b9_68
                    value_85 = _storage._copy_722c8d56560652(value_84, False)
                    _stmt_stack[-1].append(value_85)
                    value_86 = _Cell(value_85)
                    _stmt_stack[-1].append(value_86)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_87 = "resize"
                            value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
                            _stmt_stack[-1].append(value_88)
                            value_89 = _Cell(value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = local_t2p_l32677_f261fdc9d3_8
                            value_91 = _Cell(value_90)
                            _stmt_stack[-1].append(value_91)
                            value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = _roots.keep(_Vector([value_89, value_93], 2))
                            local_t2p_l32682_831ff871be_94 = _roots.bind(_Cell(value_94))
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
                        value_96 = _roots.keep(local_t2p_l32682_831ff871be_94)
                        value_97 = value_96
                    value_98 = _Cell(value_97)
                    _stmt_stack[-1].append(value_98)
                    value_99 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_80, value_83, value_86, value_98)
                    _stmt_stack[-1].append(value_99)
                    value_100 = value_99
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
                value_101 = _Cell("")
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(0.0)
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell("")
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(False)
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(True)
                _stmt_stack[-1].append(value_105)
                value_106 = local_t2p_l32677_f261fdc9d3_8
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                def value_108(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_packages_client_ui_primitives_src_client_da8fa6dfdc(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_109 = capture0.get()
                        value_110 = _Cell(value_109)
                        return value_108(value_110)
                    return _Function(fn_packages_client_ui_primitives_src_client_da8fa6dfdc, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_da8fa6dfdc), (state, capture0,))
                value_111 = _roots.keep(value_108(value_107))
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_101, value_102, value_103, value_104, value_105, value_112)
                _stmt_stack[-1].append(value_113)
                _roots.operands[0].append(value_113)
                return value_113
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
                value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_114)
                return value_114
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_packages_client_ui_primitives_src_client_6e8feede43(state, local_t2p_l32683_23ffa531fd_0, local_t2p_l32684_bd6bcffcbd_1, local_t2p_l32685_a7fad02d8f_2, local_t2p_l32686_d569a7bad3_3, local_t2p_l32687_d9c4aaacc4_4, local_t2p_l32688_1d82521599_5):
    "Generated function: fn_packages_client_ui_primitives_src_client_6e8feede43"
    with state._heap.frame(state, (local_t2p_l32683_23ffa531fd_0, local_t2p_l32684_bd6bcffcbd_1, local_t2p_l32685_a7fad02d8f_2, local_t2p_l32686_d569a7bad3_3, local_t2p_l32687_d9c4aaacc4_4, local_t2p_l32688_1d82521599_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l32683_23ffa531fd_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l32684_bd6bcffcbd_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l32688_1d82521599_5.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l32685_a7fad02d8f_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l32686_d569a7bad3_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = fn_packages_client_ui_primitives_src_client_4b84188b15(state, value_9, value_11, value_13, value_16, value_19)
                _stmt_stack[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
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

_linked_fn_packages_client_ui_primitives_src_client_f6da248780 = False
def fn_packages_client_ui_primitives_src_client_f6da248780(state, local_t2p_l32689_29a639a7eb_0, local_t2p_l32690_73d7fe4fa6_1, local_t2p_l32691_01944b80dd_2, local_t2p_l32692_02882d8d9f_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_f6da248780"
    global _linked_fn_packages_client_ui_primitives_src_client_f6da248780, unit_232313f05355, unit_51fda80c043a, unit_54c15ed27d95, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_8b300091eaac, unit_8b67329c2df2, unit_a3f5c78ce292, unit_c0be01d7a087, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_client_f6da248780:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_react.units import jsx_runtime_f863ed3915 as unit_54c15ed27d95
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.packages.client.ui_primitives.src.client import Toast_module_4dedd6c6e9 as unit_8b300091eaac
        from pcc_js.runtime.units.runtime_source import jsx_25e8e43c2a as unit_8b67329c2df2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_react.units import index_10445c2f51 as unit_c0be01d7a087
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_client_f6da248780 = True
    with state._heap.frame(state, (local_t2p_l32689_29a639a7eb_0, local_t2p_l32690_73d7fe4fa6_1, local_t2p_l32691_01944b80dd_2, local_t2p_l32692_02882d8d9f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("__moduleExports")
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("__moduleExports")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_6, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l32693_f1d99b0ef1_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l32693_f1d99b0ef1_9)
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
                        value_11 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("jsxs")
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell("react/jsx-runtime")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_12, value_13, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l32694_31ed260b37_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l32694_31ed260b37_15)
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
                        value_17 = state.global____npm_cache_packages_40d85676dee7ae0556_51b73e8781.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell("Fragment")
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell("Fragment")
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_18, value_19, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l32695_dfc27271dd_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l32695_dfc27271dd_21)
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
                        value_23 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l32696_58b698b624_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l32696_58b698b624_23)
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
                        value_25 = _Vector([], 0)
                        local_t2p_l32697_23798a4d68_25 = _roots.bind(_Cell(value_25))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_27 = _roots.keep(local_t2p_l32697_23798a4d68_25)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell("\n            ")
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAppendText_7406____1660082526(state, value_28, value_29)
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
                        value_31 = local_t2p_l32697_23798a4d68_25.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l32692_02882d8d9f_3.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _storage._copy_722c8d56560652(value_32, False)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell("prefix")
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_34, value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = value_31.capacity
                        try:
                            value_31.cells.append(_Cell(value_36))
                            value_38 = len(value_31.cells)
                            value_31.capacity = value_37 if value_38 <= value_37 else max(value_38, max(1, value_37 * 2))
                            if value_31.capacity != value_37:
                                value_31.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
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
                        value_39 = _roots.keep(local_t2p_l32697_23798a4d68_25)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell("\n            ")
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAppendText_7406____1660082526(state, value_40, value_41)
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
                        value_43 = local_t2p_l32697_23798a4d68_25.get()
                        _stmt_stack[-1].append(value_43)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_44 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = _Cell("__moduleExports")
                                _stmt_stack[-1].append(value_46)
                                value_47 = _Cell("__moduleExports")
                                _stmt_stack[-1].append(value_47)
                                value_48 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_45, value_46, value_47)
                                _stmt_stack[-1].append(value_48)
                                local_t2p_l32698_7c4046f2df_48 = value_48
                                _roots.scopes[-1].append(local_t2p_l32698_7c4046f2df_48)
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
                                value_50 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                                _stmt_stack[-1].append(value_50)
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = _Cell("jsx")
                                _stmt_stack[-1].append(value_52)
                                value_53 = _Cell("react/jsx-runtime")
                                _stmt_stack[-1].append(value_53)
                                value_54 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_51, value_52, value_53)
                                _stmt_stack[-1].append(value_54)
                                local_t2p_l32699_55a4423395_54 = value_54
                                _roots.scopes[-1].append(local_t2p_l32699_55a4423395_54)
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
                                value_56 = "button"
                                value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
                                local_t2p_l32700_76ded7b4d4_57 = value_57
                                _roots.scopes[-1].append(local_t2p_l32700_76ded7b4d4_57)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_59 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                _stmt_stack[-1].append(value_59)
                                local_t2p_l32701_0f8ed9124c_59 = value_59
                                _roots.scopes[-1].append(local_t2p_l32701_0f8ed9124c_59)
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
                                value_61 = local_t2p_l32701_0f8ed9124c_59
                                value_62 = _storage._copy_722c8d56560652(value_61, False)
                                _stmt_stack[-1].append(value_62)
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = _Cell("type")
                                _stmt_stack[-1].append(value_64)
                                value_65 = _Cell("\"button\"")
                                _stmt_stack[-1].append(value_65)
                                value_66 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAttribute_6286____706e7143b5(state, value_65)
                                _stmt_stack[-1].append(value_66)
                                value_67 = _Cell(value_66)
                                _stmt_stack[-1].append(value_67)
                                value_68 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_63, value_64, value_67)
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
                                value_69 = local_t2p_l32701_0f8ed9124c_59
                                value_70 = _storage._copy_722c8d56560652(value_69, False)
                                _stmt_stack[-1].append(value_70)
                                value_71 = _Cell(value_70)
                                _stmt_stack[-1].append(value_71)
                                value_72 = _Cell("className")
                                _stmt_stack[-1].append(value_72)
                                value_73 = state.global_t2p_css_b69782da2bf1814a0d6ce035fbfeb634_6c0f3924cb.get()
                                _stmt_stack[-1].append(value_73)
                                value_74 = _Cell(value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = _Cell("default")
                                _stmt_stack[-1].append(value_75)
                                value_76 = _Cell("css")
                                _stmt_stack[-1].append(value_76)
                                value_77 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_74, value_75, value_76)
                                _stmt_stack[-1].append(value_77)
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                value_79 = _Cell("action")
                                _stmt_stack[-1].append(value_79)
                                value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_78, value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = _Cell(value_80)
                                _stmt_stack[-1].append(value_81)
                                value_82 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_71, value_72, value_81)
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
                                value_83 = local_t2p_l32701_0f8ed9124c_59
                                value_84 = _storage._copy_722c8d56560652(value_83, False)
                                _stmt_stack[-1].append(value_84)
                                value_85 = _Cell(value_84)
                                _stmt_stack[-1].append(value_85)
                                value_86 = _Cell("onClick")
                                _stmt_stack[-1].append(value_86)
                                value_87 = local_t2p_l32692_02882d8d9f_3.get()
                                _stmt_stack[-1].append(value_87)
                                value_88 = _storage._copy_722c8d56560652(value_87, False)
                                _stmt_stack[-1].append(value_88)
                                value_89 = _Cell(value_88)
                                _stmt_stack[-1].append(value_89)
                                value_90 = _Cell("onClick")
                                _stmt_stack[-1].append(value_90)
                                value_91 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_89, value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = _Cell(value_91)
                                _stmt_stack[-1].append(value_92)
                                value_93 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_85, value_86, value_92)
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
                                value_94 = _Vector([], 0)
                                local_t2p_l32702_264efdfd26_94 = _roots.bind(_Cell(value_94))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_96 = _roots.keep(local_t2p_l32702_264efdfd26_94)
                                value_97 = _Cell(value_96)
                                _stmt_stack[-1].append(value_97)
                                value_98 = _Cell("\n              ")
                                _stmt_stack[-1].append(value_98)
                                value_99 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAppendText_7406____1660082526(state, value_97, value_98)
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
                                value_100 = local_t2p_l32702_264efdfd26_94.get()
                                _stmt_stack[-1].append(value_100)
                                value_101 = local_t2p_l32692_02882d8d9f_3.get()
                                _stmt_stack[-1].append(value_101)
                                value_102 = _storage._copy_722c8d56560652(value_101, False)
                                _stmt_stack[-1].append(value_102)
                                value_103 = _Cell(value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = _Cell("label")
                                _stmt_stack[-1].append(value_104)
                                value_105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_103, value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = value_100.capacity
                                try:
                                    value_100.cells.append(_Cell(value_105))
                                    value_107 = len(value_100.cells)
                                    value_100.capacity = value_106 if value_107 <= value_106 else max(value_107, max(1, value_106 * 2))
                                    if value_100.capacity != value_106:
                                        value_100.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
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
                                value_108 = _roots.keep(local_t2p_l32702_264efdfd26_94)
                                value_109 = _Cell(value_108)
                                _stmt_stack[-1].append(value_109)
                                value_110 = _Cell("\n            ")
                                _stmt_stack[-1].append(value_110)
                                value_111 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAppendText_7406____1660082526(state, value_109, value_110)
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
                                value_112 = local_t2p_l32701_0f8ed9124c_59
                                value_113 = _storage._copy_722c8d56560652(value_112, False)
                                _stmt_stack[-1].append(value_113)
                                value_114 = _Cell(value_113)
                                _stmt_stack[-1].append(value_114)
                                value_115 = _Cell("children")
                                _stmt_stack[-1].append(value_115)
                                value_116 = local_t2p_l32702_264efdfd26_94.get()
                                _stmt_stack[-1].append(value_116)
                                if 0 < 0 or 0 >= len(value_116.cells):
                                    raise PortableFault(1, None)
                                value_117 = value_116.cells[0].get()
                                _stmt_stack[-1].append(value_117)
                                value_118 = _storage._copy_722c8d56560652(value_117, False)
                                _stmt_stack[-1].append(value_118)
                                value_119 = _Cell(value_118)
                                _stmt_stack[-1].append(value_119)
                                value_120 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_114, value_115, value_119)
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
                            value_121 = local_t2p_l32699_55a4423395_54
                            value_122 = _storage._copy_722c8d56560652(value_121, False)
                            _stmt_stack[-1].append(value_122)
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = local_t2p_l32698_7c4046f2df_48
                            value_125 = _storage._copy_722c8d56560652(value_124, False)
                            _stmt_stack[-1].append(value_125)
                            value_126 = _Cell(value_125)
                            _stmt_stack[-1].append(value_126)
                            with _roots.heap.scope_context:
                                try:
                                    value_127 = local_t2p_l32700_76ded7b4d4_57
                                    value_128 = _storage._copy_722c8d56560652(value_127, False)
                                    value_129 = _Cell(value_128)
                                    value_130 = local_t2p_l32701_0f8ed9124c_59
                                    value_131 = _storage._copy_722c8d56560652(value_130, False)
                                    value_132 = _Cell(value_131)
                                    value_133 = _Vector([value_129, value_132], 2)
                                    local_t2p_l32703_510df7feab_133 = _roots.bind(_Cell(value_133))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_135 = _roots.keep(local_t2p_l32703_510df7feab_133)
                                value_136 = value_135
                            value_137 = _Cell(value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_123, value_126, value_137)
                            _stmt_stack[-1].append(value_138)
                            value_139 = value_138
                        value_140 = value_43.capacity
                        try:
                            value_43.cells.append(_Cell(value_139))
                            value_141 = len(value_43.cells)
                            value_43.capacity = value_140 if value_141 <= value_140 else max(value_141, max(1, value_140 * 2))
                            if value_43.capacity != value_140:
                                value_43.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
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
                        value_142 = _roots.keep(local_t2p_l32697_23798a4d68_25)
                        value_143 = _Cell(value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = _Cell("\n          ")
                        _stmt_stack[-1].append(value_144)
                        value_145 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAppendText_7406____1660082526(state, value_143, value_144)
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
                        value_146 = local_t2p_l32696_58b698b624_23
                        value_147 = _storage._copy_722c8d56560652(value_146, False)
                        _stmt_stack[-1].append(value_147)
                        value_148 = _Cell(value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = _Cell("children")
                        _stmt_stack[-1].append(value_149)
                        value_150 = _roots.keep(local_t2p_l32697_23798a4d68_25)
                        value_151 = _Cell(value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = _Cell(value_152)
                        _stmt_stack[-1].append(value_153)
                        value_154 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_148, value_149, value_153)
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
                    value_155 = local_t2p_l32694_31ed260b37_15
                    value_156 = _storage._copy_722c8d56560652(value_155, False)
                    _stmt_stack[-1].append(value_156)
                    value_157 = _Cell(value_156)
                    _stmt_stack[-1].append(value_157)
                    value_158 = local_t2p_l32693_f1d99b0ef1_9
                    value_159 = _storage._copy_722c8d56560652(value_158, False)
                    _stmt_stack[-1].append(value_159)
                    value_160 = _Cell(value_159)
                    _stmt_stack[-1].append(value_160)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_161 = local_t2p_l32695_dfc27271dd_21
                            value_162 = _storage._copy_722c8d56560652(value_161, False)
                            _stmt_stack[-1].append(value_162)
                            value_163 = _Cell(value_162)
                            _stmt_stack[-1].append(value_163)
                            value_164 = local_t2p_l32696_58b698b624_23
                            value_165 = _storage._copy_722c8d56560652(value_164, False)
                            _stmt_stack[-1].append(value_165)
                            value_166 = _Cell(value_165)
                            _stmt_stack[-1].append(value_166)
                            value_167 = local_t2p_l32692_02882d8d9f_3.get()
                            _stmt_stack[-1].append(value_167)
                            value_168 = _storage._copy_722c8d56560652(value_167, False)
                            _stmt_stack[-1].append(value_168)
                            value_169 = _Cell(value_168)
                            _stmt_stack[-1].append(value_169)
                            value_170 = _Cell("label")
                            _stmt_stack[-1].append(value_170)
                            value_171 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_169, value_170)
                            _stmt_stack[-1].append(value_171)
                            value_172 = _Cell(value_171)
                            _stmt_stack[-1].append(value_172)
                            value_173 = _roots.keep(_Vector([value_163, value_166, value_172], 3))
                            local_t2p_l32704_15c1b9d819_173 = _roots.bind(_Cell(value_173))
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
                        value_175 = _roots.keep(local_t2p_l32704_15c1b9d819_173)
                        value_176 = value_175
                    value_177 = _Cell(value_176)
                    _stmt_stack[-1].append(value_177)
                    value_178 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_157, value_160, value_177)
                    _stmt_stack[-1].append(value_178)
                    value_179 = value_178
                _roots.operands[0].append(value_179)
                return value_179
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

_linked_fn_packages_client_ui_primitives_src_client_3544bd0df2 = False
def fn_packages_client_ui_primitives_src_client_3544bd0df2(state, local_t2p_l32705_b8a5b5cd74_0, local_t2p_l32706_0682209e8b_1, local_t2p_l32707_ef0ead444f_2, local_t2p_l32708_582b4049ae_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_3544bd0df2"
    global _linked_fn_packages_client_ui_primitives_src_client_3544bd0df2, unit_51fda80c043a
    if not _linked_fn_packages_client_ui_primitives_src_client_3544bd0df2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_ui_primitives_src_client_3544bd0df2 = True
    with state._heap.frame(state, (local_t2p_l32705_b8a5b5cd74_0, local_t2p_l32706_0682209e8b_1, local_t2p_l32707_ef0ead444f_2, local_t2p_l32708_582b4049ae_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l32708_582b4049ae_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l32705_b8a5b5cd74_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l32706_0682209e8b_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l32708_582b4049ae_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_packages_client_ui_primitives_src_client_f6da248780(state, value_6, value_9, value_12, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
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

_linked_fn_packages_client_ui_primitives_src_client_7aa43317cf = False
def fn_packages_client_ui_primitives_src_client_7aa43317cf(state, local_t2p_l32709_d804b0eb3d_0, local_t2p_l32710_2c261c8ab4_1, local_t2p_l32711_b242fd1bbb_2, local_t2p_l32712_26a6d5fb17_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_7aa43317cf"
    global _linked_fn_packages_client_ui_primitives_src_client_7aa43317cf, unit_51fda80c043a
    if not _linked_fn_packages_client_ui_primitives_src_client_7aa43317cf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_ui_primitives_src_client_7aa43317cf = True
    with state._heap.frame(state, (local_t2p_l32709_d804b0eb3d_0, local_t2p_l32710_2c261c8ab4_1, local_t2p_l32711_b242fd1bbb_2, local_t2p_l32712_26a6d5fb17_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l32710_2c261c8ab4_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l32712_26a6d5fb17_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l32709_d804b0eb3d_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l32712_26a6d5fb17_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_packages_client_ui_primitives_src_client_71ffd7e7d3(state, value_7, value_9, value_12, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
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

def fn_packages_client_ui_primitives_src_client_4056531742(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_4056531742"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_3fac3940d9.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_9a68bda1e5 = False
def fn_packages_client_ui_primitives_src_client_9a68bda1e5(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_9a68bda1e5"
    global _linked_fn_packages_client_ui_primitives_src_client_9a68bda1e5, unit_73e301235121
    if not _linked_fn_packages_client_ui_primitives_src_client_9a68bda1e5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_packages_client_ui_primitives_src_client_9a68bda1e5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("packages_client_ui_primitives_src_client_Toast_tsx:2667")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("Toast")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_packages_client_ui_primitives_src_client_7aa43317cf(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_packages_client_ui_primitives_src_client_7aa43317cf, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_7aa43317cf), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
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

_linked_fn_packages_client_ui_primitives_src_client_daadc8cf5b = False
def fn_packages_client_ui_primitives_src_client_daadc8cf5b(state) -> None:
    "Generated function: fn_packages_client_ui_primitives_src_client_daadc8cf5b"
    global _linked_fn_packages_client_ui_primitives_src_client_daadc8cf5b, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_daadc8cf5b:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_daadc8cf5b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_packages_client_ui_primitives_src_client_3fac3940d9.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_client_8e9dde490a(state)
                    def clone():
                        return value_3()
                    return _Function(fn_packages_client_ui_primitives_src_client_8e9dde490a, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_8e9dde490a), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_client_869fbd8b29(state)
                    def clone():
                        return value_6()
                    return _Function(fn_packages_client_ui_primitives_src_client_869fbd8b29, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_869fbd8b29), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_2, value_5, value_8)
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
                value_10 = state.global_packages_client_ui_primitives_src_client_3fac3940d9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_client_64fee64221(state)
                    def clone():
                        return value_12()
                    return _Function(fn_packages_client_ui_primitives_src_client_64fee64221, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_64fee64221), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_client_91328515db(state)
                    def clone():
                        return value_15()
                    return _Function(fn_packages_client_ui_primitives_src_client_91328515db, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_91328515db), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_11, value_14, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_e4de3908e2 = False
def fn_packages_client_ui_primitives_src_client_e4de3908e2(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_e4de3908e2"
    global _linked_fn_packages_client_ui_primitives_src_client_e4de3908e2, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_e4de3908e2:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_e4de3908e2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("HOLD_MS")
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

_linked_fn_packages_client_ui_primitives_src_client_d168537d6a = False
def fn_packages_client_ui_primitives_src_client_d168537d6a(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_d168537d6a"
    global _linked_fn_packages_client_ui_primitives_src_client_d168537d6a, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_d168537d6a:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_d168537d6a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("FADE_MS")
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

_linked_fn_packages_client_ui_primitives_src_client_9352b5f6d4 = False
def fn_packages_client_ui_primitives_src_client_9352b5f6d4(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_9352b5f6d4"
    global _linked_fn_packages_client_ui_primitives_src_client_9352b5f6d4, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_9352b5f6d4:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_9352b5f6d4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l72899_6fd0acd975_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l72899_6fd0acd975_1)
                    value_4 = value_3
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_5)
                _stmt_stack[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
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

def fn_packages_client_ui_primitives_src_client_026421b388(state) -> None:
    "Generated function: fn_packages_client_ui_primitives_src_client_026421b388"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_packages_client_ui_primitives_src_client_daadc8cf5b(state)
                return value_1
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

def fn_packages_client_ui_primitives_src_client_d9308f58d5(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_d9308f58d5"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_packages_client_ui_primitives_src_client_e4de3908e2(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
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

def fn_packages_client_ui_primitives_src_client_2ac01d202e(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_2ac01d202e"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_packages_client_ui_primitives_src_client_d168537d6a(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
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

def fn_packages_client_ui_primitives_src_client_b9b8ed4436(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_b9b8ed4436"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_packages_client_ui_primitives_src_client_9352b5f6d4(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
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

def fn_packages_client_ui_primitives_src_client_9f9b953955(state) -> None:
    "Generated function: fn_packages_client_ui_primitives_src_client_9f9b953955"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_packages_client_ui_primitives_src_client_026421b388(state)
                return value_1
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
