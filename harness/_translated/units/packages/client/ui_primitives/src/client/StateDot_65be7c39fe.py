# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_ui_primitives_src_client_68ae19768f = False
def fn_packages_client_ui_primitives_src_client_68ae19768f(state, local_t2p_l33204_cf0b7a8c92_0, local_t2p_l33205_e52a3105b8_1, local_t2p_l33206_0276396678_2, local_t2p_l33207_552407b7bc_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_68ae19768f"
    global _linked_fn_packages_client_ui_primitives_src_client_68ae19768f, unit_185a29e739ab, unit_232313f05355, unit_51fda80c043a, unit_54c15ed27d95, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_8b67329c2df2, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c0be01d7a087, unit_d0941e90767a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e99b4e606281, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_68ae19768f:
        from harness._translated.units.packages.client.ui_primitives.src.client import StateDot_module_8548aa95d3 as unit_185a29e739ab
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_react.units import jsx_runtime_f863ed3915 as unit_54c15ed27d95
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import jsx_25e8e43c2a as unit_8b67329c2df2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_react.units import index_10445c2f51 as unit_c0be01d7a087
        from pcc_npm_clsx.units.dist import clsx_b905da9638 as unit_d0941e90767a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from harness._translated.units.packages.client.ui_primitives.src.client import useOngoingLoaderClock_5bb3f21488 as unit_e99b4e606281
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_68ae19768f = True
    with state._heap.frame(state, (local_t2p_l33204_cf0b7a8c92_0, local_t2p_l33205_e52a3105b8_1, local_t2p_l33206_0276396678_2, local_t2p_l33207_552407b7bc_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l33207_552407b7bc_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l33208_126df15794_8 = value_8
                _roots.scopes[-1].append(local_t2p_l33208_126df15794_8)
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
                value_10 = local_t2p_l33208_126df15794_8
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("edge")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l33209_7dd5dfa628_14 = value_14
                _roots.scopes[-1].append(local_t2p_l33209_7dd5dfa628_14)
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
                value_16 = local_t2p_l33208_126df15794_8
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("className")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l33210_d75df804b2_20 = value_20
                _roots.scopes[-1].append(local_t2p_l33210_d75df804b2_20)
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
                value_22 = _Cell("root")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(False)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l33211_f7c72db175_24 = value_24
                _roots.scopes[-1].append(local_t2p_l33211_f7c72db175_24)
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
                value_26 = _Cell("spinnerStyle")
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(False)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                local_t2p_l33212_df4ba6469c_28 = value_28
                _roots.scopes[-1].append(local_t2p_l33212_df4ba6469c_28)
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
                value_30 = local_t2p_l33211_f7c72db175_24
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_32 = state.global____npm_cache_packages_40d85676dee7ae0556_51b73e8781.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell("__moduleExports")
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell("__moduleExports")
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_33, value_34, value_35)
                        _stmt_stack[-1].append(value_36)
                        local_t2p_l33213_571cd9ede0_36 = value_36
                        _roots.scopes[-1].append(local_t2p_l33213_571cd9ede0_36)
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
                        value_38 = local_t2p_l33213_571cd9ede0_36
                        value_39 = _storage._copy_722c8d56560652(value_38, False)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = "useRef"
                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_40, value_43)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l33214_479d944582_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l33214_479d944582_44)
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
                        value_46 = local_t2p_l33213_571cd9ede0_36
                        value_47 = _storage._copy_722c8d56560652(value_46, False)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l33214_479d944582_44
                        value_50 = _storage._copy_722c8d56560652(value_49, False)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_48, value_51)
                        _stmt_stack[-1].append(value_52)
                        local_t2p_l33215_4e2977dc39_52 = value_52
                        _roots.scopes[-1].append(local_t2p_l33215_4e2977dc39_52)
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
                    value_54 = local_t2p_l33215_4e2977dc39_52
                    value_55 = _storage._copy_722c8d56560652(value_54, False)
                    _stmt_stack[-1].append(value_55)
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = local_t2p_l33213_571cd9ede0_36
                    value_58 = _storage._copy_722c8d56560652(value_57, False)
                    _stmt_stack[-1].append(value_58)
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = local_t2p_l33214_479d944582_44
                    value_61 = _storage._copy_722c8d56560652(value_60, False)
                    _stmt_stack[-1].append(value_61)
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    with _roots.heap.scope_context:
                        try:
                            value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            value_64 = _Cell(value_63)
                            value_65 = _Vector([value_64], 1)
                            local_t2p_l33216_35bbde3a50_65 = _roots.bind(_Cell(value_65))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_67 = _roots.keep(local_t2p_l33216_35bbde3a50_65)
                        value_68 = value_67
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    value_70 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_56, value_59, value_62, value_69)
                    _stmt_stack[-1].append(value_70)
                    value_71 = value_70
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_31, value_72)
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
                value_74 = state.global_packages_client_ui_primitives_src_client_fe9f5eff60.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell("useOngoingLoaderClock")
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell("useOngoingLoaderClock")
                _stmt_stack[-1].append(value_77)
                value_78 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_75, value_76, value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_82 = local_t2p_l33211_f7c72db175_24
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = _roots.keep(_Vector([value_85], 1))
                        local_t2p_l33217_0ed389613d_86 = _roots.bind(_Cell(value_86))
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
                    value_88 = _roots.keep(local_t2p_l33217_0ed389613d_86)
                    value_89 = value_88
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell("useOngoingLoaderClock")
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(True)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_79, value_81, value_90, value_91, value_92)
                _stmt_stack[-1].append(value_93)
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
                value_94 = local_t2p_l33212_df4ba6469c_28
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_96 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        _stmt_stack[-1].append(value_96)
                        local_t2p_l33218_72d2bd3b8d_96 = value_96
                        _roots.scopes[-1].append(local_t2p_l33218_72d2bd3b8d_96)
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
                        value_98 = local_t2p_l33218_72d2bd3b8d_96
                        value_99 = _storage._copy_722c8d56560652(value_98, False)
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell("width")
                        _stmt_stack[-1].append(value_101)
                        value_102 = local_t2p_l33209_7dd5dfa628_14
                        value_103 = _storage._copy_722c8d56560652(value_102, False)
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_100, value_101, value_104)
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
                        value_106 = local_t2p_l33218_72d2bd3b8d_96
                        value_107 = _storage._copy_722c8d56560652(value_106, False)
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell(value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell("height")
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l33209_7dd5dfa628_14
                        value_111 = _storage._copy_722c8d56560652(value_110, False)
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_108, value_109, value_112)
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
                        value_114 = local_t2p_l33218_72d2bd3b8d_96
                        value_115 = _storage._copy_722c8d56560652(value_114, False)
                        _stmt_stack[-1].append(value_115)
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell("--dsh-state-dot-stroke")
                        _stmt_stack[-1].append(value_117)
                        value_118 = ""
                        value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_118,))
                        _stmt_stack[-1].append(value_119)
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = local_t2p_l33209_7dd5dfa628_14
                        value_122 = _storage._copy_722c8d56560652(value_121, False)
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = 12.0
                        value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_124,))
                        _stmt_stack[-1].append(value_125)
                        value_126 = _Cell(value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDivide_370747____d7327569b1(state, value_123, value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = "px"
                        value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_131,))
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_130, value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_120, value_135)
                        _stmt_stack[-1].append(value_136)
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_116, value_117, value_137)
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
                        value_139 = local_t2p_l33218_72d2bd3b8d_96
                        value_140 = _storage._copy_722c8d56560652(value_139, False)
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = _Cell("--dsh-state-dot-inset")
                        _stmt_stack[-1].append(value_142)
                        value_143 = ""
                        value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_143,))
                        _stmt_stack[-1].append(value_144)
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = local_t2p_l33209_7dd5dfa628_14
                        value_147 = _storage._copy_722c8d56560652(value_146, False)
                        _stmt_stack[-1].append(value_147)
                        value_148 = _Cell(value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = 16.0
                        value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_149,))
                        _stmt_stack[-1].append(value_150)
                        value_151 = _Cell(value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDivide_370747____d7327569b1(state, value_148, value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = _Cell(value_152)
                        _stmt_stack[-1].append(value_153)
                        value_154 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_153)
                        _stmt_stack[-1].append(value_154)
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        value_156 = "px"
                        value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_156,))
                        _stmt_stack[-1].append(value_157)
                        value_158 = _Cell(value_157)
                        _stmt_stack[-1].append(value_158)
                        value_159 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_155, value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        value_161 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_145, value_160)
                        _stmt_stack[-1].append(value_161)
                        value_162 = _Cell(value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_141, value_142, value_162)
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
                    value_164 = local_t2p_l33218_72d2bd3b8d_96
                    value_165 = _storage._copy_722c8d56560652(value_164, False)
                    _stmt_stack[-1].append(value_165)
                    value_166 = value_165
                value_167 = _Cell(value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_95, value_167)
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
                        value_169 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                        _stmt_stack[-1].append(value_169)
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = _Cell("__moduleExports")
                        _stmt_stack[-1].append(value_171)
                        value_172 = _Cell("__moduleExports")
                        _stmt_stack[-1].append(value_172)
                        value_173 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_170, value_171, value_172)
                        _stmt_stack[-1].append(value_173)
                        local_t2p_l33219_c42b05d91d_173 = value_173
                        _roots.scopes[-1].append(local_t2p_l33219_c42b05d91d_173)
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
                        value_175 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                        _stmt_stack[-1].append(value_175)
                        value_176 = _Cell(value_175)
                        _stmt_stack[-1].append(value_176)
                        value_177 = _Cell("jsxs")
                        _stmt_stack[-1].append(value_177)
                        value_178 = _Cell("react/jsx-runtime")
                        _stmt_stack[-1].append(value_178)
                        value_179 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_176, value_177, value_178)
                        _stmt_stack[-1].append(value_179)
                        local_t2p_l33220_d236cd52e5_179 = value_179
                        _roots.scopes[-1].append(local_t2p_l33220_d236cd52e5_179)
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
                        value_181 = "span"
                        value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_181,))
                        local_t2p_l33221_201aa88f12_182 = value_182
                        _roots.scopes[-1].append(local_t2p_l33221_201aa88f12_182)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_184 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        _stmt_stack[-1].append(value_184)
                        local_t2p_l33222_751148e710_184 = value_184
                        _roots.scopes[-1].append(local_t2p_l33222_751148e710_184)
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
                        value_186 = local_t2p_l33222_751148e710_184
                        value_187 = _storage._copy_722c8d56560652(value_186, False)
                        _stmt_stack[-1].append(value_187)
                        value_188 = _Cell(value_187)
                        _stmt_stack[-1].append(value_188)
                        value_189 = _Cell("ref")
                        _stmt_stack[-1].append(value_189)
                        value_190 = local_t2p_l33211_f7c72db175_24
                        value_191 = _Cell(value_190)
                        _stmt_stack[-1].append(value_191)
                        value_192 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_191)
                        _stmt_stack[-1].append(value_192)
                        value_193 = _Cell(value_192)
                        _stmt_stack[-1].append(value_193)
                        value_194 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_188, value_189, value_193)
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
                        value_195 = local_t2p_l33222_751148e710_184
                        value_196 = _storage._copy_722c8d56560652(value_195, False)
                        _stmt_stack[-1].append(value_196)
                        value_197 = _Cell(value_196)
                        _stmt_stack[-1].append(value_197)
                        value_198 = _Cell("className")
                        _stmt_stack[-1].append(value_198)
                        value_199 = state.global____npm_cache_packages_7989b441606d52b056_9c6841c317.get()
                        _stmt_stack[-1].append(value_199)
                        value_200 = _Cell(value_199)
                        _stmt_stack[-1].append(value_200)
                        value_201 = _Cell("default")
                        _stmt_stack[-1].append(value_201)
                        value_202 = _Cell("clsx")
                        _stmt_stack[-1].append(value_202)
                        value_203 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_200, value_201, value_202)
                        _stmt_stack[-1].append(value_203)
                        value_204 = _Cell(value_203)
                        _stmt_stack[-1].append(value_204)
                        value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_205)
                        value_206 = _Cell(value_205)
                        _stmt_stack[-1].append(value_206)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_207 = state.global_t2p_css_f4920eaf8ad852afd61fa35dcaa11ca8_70c06874c2.get()
                                _stmt_stack[-1].append(value_207)
                                value_208 = _Cell(value_207)
                                _stmt_stack[-1].append(value_208)
                                value_209 = _Cell("default")
                                _stmt_stack[-1].append(value_209)
                                value_210 = _Cell("css")
                                _stmt_stack[-1].append(value_210)
                                value_211 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_208, value_209, value_210)
                                _stmt_stack[-1].append(value_211)
                                value_212 = _Cell(value_211)
                                _stmt_stack[-1].append(value_212)
                                value_213 = _Cell("spinner")
                                _stmt_stack[-1].append(value_213)
                                value_214 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_212, value_213)
                                _stmt_stack[-1].append(value_214)
                                value_215 = _Cell(value_214)
                                _stmt_stack[-1].append(value_215)
                                value_216 = local_t2p_l33210_d75df804b2_20
                                value_217 = _storage._copy_722c8d56560652(value_216, False)
                                _stmt_stack[-1].append(value_217)
                                value_218 = _Cell(value_217)
                                _stmt_stack[-1].append(value_218)
                                value_219 = _roots.keep(_Vector([value_215, value_218], 2))
                                local_t2p_l33223_2341b2b5ae_219 = _roots.bind(_Cell(value_219))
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
                            value_221 = _roots.keep(local_t2p_l33223_2341b2b5ae_219)
                            value_222 = value_221
                        value_223 = _Cell(value_222)
                        _stmt_stack[-1].append(value_223)
                        value_224 = _Cell("clsx")
                        _stmt_stack[-1].append(value_224)
                        value_225 = _Cell(True)
                        _stmt_stack[-1].append(value_225)
                        value_226 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_204, value_206, value_223, value_224, value_225)
                        _stmt_stack[-1].append(value_226)
                        value_227 = _Cell(value_226)
                        _stmt_stack[-1].append(value_227)
                        value_228 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_197, value_198, value_227)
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
                        value_229 = local_t2p_l33222_751148e710_184
                        value_230 = _storage._copy_722c8d56560652(value_229, False)
                        _stmt_stack[-1].append(value_230)
                        value_231 = _Cell(value_230)
                        _stmt_stack[-1].append(value_231)
                        value_232 = _Cell("data-state")
                        _stmt_stack[-1].append(value_232)
                        value_233 = _Cell("\"ongoing\"")
                        _stmt_stack[-1].append(value_233)
                        value_234 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAttribute_6286____706e7143b5(state, value_233)
                        _stmt_stack[-1].append(value_234)
                        value_235 = _Cell(value_234)
                        _stmt_stack[-1].append(value_235)
                        value_236 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_231, value_232, value_235)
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
                        value_237 = local_t2p_l33222_751148e710_184
                        value_238 = _storage._copy_722c8d56560652(value_237, False)
                        _stmt_stack[-1].append(value_238)
                        value_239 = _Cell(value_238)
                        _stmt_stack[-1].append(value_239)
                        value_240 = _Cell("style")
                        _stmt_stack[-1].append(value_240)
                        value_241 = local_t2p_l33212_df4ba6469c_28
                        value_242 = _Cell(value_241)
                        _stmt_stack[-1].append(value_242)
                        value_243 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_242)
                        _stmt_stack[-1].append(value_243)
                        value_244 = _Cell(value_243)
                        _stmt_stack[-1].append(value_244)
                        value_245 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_239, value_240, value_244)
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
                        value_246 = local_t2p_l33222_751148e710_184
                        value_247 = _storage._copy_722c8d56560652(value_246, False)
                        _stmt_stack[-1].append(value_247)
                        value_248 = _Cell(value_247)
                        _stmt_stack[-1].append(value_248)
                        value_249 = _Cell("aria-hidden")
                        _stmt_stack[-1].append(value_249)
                        value_250 = _Cell("\"true\"")
                        _stmt_stack[-1].append(value_250)
                        value_251 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAttribute_6286____706e7143b5(state, value_250)
                        _stmt_stack[-1].append(value_251)
                        value_252 = _Cell(value_251)
                        _stmt_stack[-1].append(value_252)
                        value_253 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_248, value_249, value_252)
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
                        value_254 = _Vector([], 0)
                        local_t2p_l33224_4e9a66c064_254 = _roots.bind(_Cell(value_254))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_256 = _roots.keep(local_t2p_l33224_4e9a66c064_254)
                        value_257 = _Cell(value_256)
                        _stmt_stack[-1].append(value_257)
                        value_258 = _Cell("\n      ")
                        _stmt_stack[-1].append(value_258)
                        value_259 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAppendText_7406____1660082526(state, value_257, value_258)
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
                        value_260 = local_t2p_l33224_4e9a66c064_254.get()
                        _stmt_stack[-1].append(value_260)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_261 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                                _stmt_stack[-1].append(value_261)
                                value_262 = _Cell(value_261)
                                _stmt_stack[-1].append(value_262)
                                value_263 = _Cell("__moduleExports")
                                _stmt_stack[-1].append(value_263)
                                value_264 = _Cell("__moduleExports")
                                _stmt_stack[-1].append(value_264)
                                value_265 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_262, value_263, value_264)
                                _stmt_stack[-1].append(value_265)
                                local_t2p_l33225_883804465a_265 = value_265
                                _roots.scopes[-1].append(local_t2p_l33225_883804465a_265)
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
                                value_267 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                                _stmt_stack[-1].append(value_267)
                                value_268 = _Cell(value_267)
                                _stmt_stack[-1].append(value_268)
                                value_269 = _Cell("jsx")
                                _stmt_stack[-1].append(value_269)
                                value_270 = _Cell("react/jsx-runtime")
                                _stmt_stack[-1].append(value_270)
                                value_271 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_268, value_269, value_270)
                                _stmt_stack[-1].append(value_271)
                                local_t2p_l33226_e00ddbfa08_271 = value_271
                                _roots.scopes[-1].append(local_t2p_l33226_e00ddbfa08_271)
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
                                value_273 = "span"
                                value_274 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_273,))
                                local_t2p_l33227_9cf693cce9_274 = value_274
                                _roots.scopes[-1].append(local_t2p_l33227_9cf693cce9_274)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_276 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                _stmt_stack[-1].append(value_276)
                                local_t2p_l33228_658e925f1b_276 = value_276
                                _roots.scopes[-1].append(local_t2p_l33228_658e925f1b_276)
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
                                value_278 = local_t2p_l33228_658e925f1b_276
                                value_279 = _storage._copy_722c8d56560652(value_278, False)
                                _stmt_stack[-1].append(value_279)
                                value_280 = _Cell(value_279)
                                _stmt_stack[-1].append(value_280)
                                value_281 = _Cell("className")
                                _stmt_stack[-1].append(value_281)
                                value_282 = state.global_t2p_css_f4920eaf8ad852afd61fa35dcaa11ca8_70c06874c2.get()
                                _stmt_stack[-1].append(value_282)
                                value_283 = _Cell(value_282)
                                _stmt_stack[-1].append(value_283)
                                value_284 = _Cell("default")
                                _stmt_stack[-1].append(value_284)
                                value_285 = _Cell("css")
                                _stmt_stack[-1].append(value_285)
                                value_286 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_283, value_284, value_285)
                                _stmt_stack[-1].append(value_286)
                                value_287 = _Cell(value_286)
                                _stmt_stack[-1].append(value_287)
                                value_288 = _Cell("spinnerTrack")
                                _stmt_stack[-1].append(value_288)
                                value_289 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_287, value_288)
                                _stmt_stack[-1].append(value_289)
                                value_290 = _Cell(value_289)
                                _stmt_stack[-1].append(value_290)
                                value_291 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_280, value_281, value_290)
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
                                value_292 = _Vector([], 0)
                                local_t2p_l33229_cd1ee901e9_292 = value_292
                                _roots.scopes[-1].append(local_t2p_l33229_cd1ee901e9_292)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_294 = local_t2p_l33226_e00ddbfa08_271
                            value_295 = _storage._copy_722c8d56560652(value_294, False)
                            _stmt_stack[-1].append(value_295)
                            value_296 = _Cell(value_295)
                            _stmt_stack[-1].append(value_296)
                            value_297 = local_t2p_l33225_883804465a_265
                            value_298 = _storage._copy_722c8d56560652(value_297, False)
                            _stmt_stack[-1].append(value_298)
                            value_299 = _Cell(value_298)
                            _stmt_stack[-1].append(value_299)
                            with _roots.heap.scope_context:
                                try:
                                    value_300 = local_t2p_l33227_9cf693cce9_274
                                    value_301 = _storage._copy_722c8d56560652(value_300, False)
                                    value_302 = _Cell(value_301)
                                    value_303 = local_t2p_l33228_658e925f1b_276
                                    value_304 = _storage._copy_722c8d56560652(value_303, False)
                                    value_305 = _Cell(value_304)
                                    value_306 = _Vector([value_302, value_305], 2)
                                    local_t2p_l33230_4e8e216af1_306 = _roots.bind(_Cell(value_306))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_308 = _roots.keep(local_t2p_l33230_4e8e216af1_306)
                                value_309 = value_308
                            value_310 = _Cell(value_309)
                            _stmt_stack[-1].append(value_310)
                            value_311 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_296, value_299, value_310)
                            _stmt_stack[-1].append(value_311)
                            value_312 = value_311
                        value_313 = value_260.capacity
                        try:
                            value_260.cells.append(_Cell(value_312))
                            value_314 = len(value_260.cells)
                            value_260.capacity = value_313 if value_314 <= value_313 else max(value_314, max(1, value_313 * 2))
                            if value_260.capacity != value_313:
                                value_260.owner = object()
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
                        value_315 = _roots.keep(local_t2p_l33224_4e9a66c064_254)
                        value_316 = _Cell(value_315)
                        _stmt_stack[-1].append(value_316)
                        value_317 = _Cell("\n      ")
                        _stmt_stack[-1].append(value_317)
                        value_318 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAppendText_7406____1660082526(state, value_316, value_317)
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
                        value_319 = local_t2p_l33224_4e9a66c064_254.get()
                        _stmt_stack[-1].append(value_319)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_320 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                                _stmt_stack[-1].append(value_320)
                                value_321 = _Cell(value_320)
                                _stmt_stack[-1].append(value_321)
                                value_322 = _Cell("__moduleExports")
                                _stmt_stack[-1].append(value_322)
                                value_323 = _Cell("__moduleExports")
                                _stmt_stack[-1].append(value_323)
                                value_324 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_321, value_322, value_323)
                                _stmt_stack[-1].append(value_324)
                                local_t2p_l33231_c942d6aa62_324 = value_324
                                _roots.scopes[-1].append(local_t2p_l33231_c942d6aa62_324)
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
                                value_326 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                                _stmt_stack[-1].append(value_326)
                                value_327 = _Cell(value_326)
                                _stmt_stack[-1].append(value_327)
                                value_328 = _Cell("jsxs")
                                _stmt_stack[-1].append(value_328)
                                value_329 = _Cell("react/jsx-runtime")
                                _stmt_stack[-1].append(value_329)
                                value_330 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_327, value_328, value_329)
                                _stmt_stack[-1].append(value_330)
                                local_t2p_l33232_ef62c5eaa8_330 = value_330
                                _roots.scopes[-1].append(local_t2p_l33232_ef62c5eaa8_330)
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
                                value_332 = "span"
                                value_333 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_332,))
                                local_t2p_l33233_4f544e8b66_333 = value_333
                                _roots.scopes[-1].append(local_t2p_l33233_4f544e8b66_333)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_335 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                _stmt_stack[-1].append(value_335)
                                local_t2p_l33234_b01da57cca_335 = value_335
                                _roots.scopes[-1].append(local_t2p_l33234_b01da57cca_335)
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
                                value_337 = local_t2p_l33234_b01da57cca_335
                                value_338 = _storage._copy_722c8d56560652(value_337, False)
                                _stmt_stack[-1].append(value_338)
                                value_339 = _Cell(value_338)
                                _stmt_stack[-1].append(value_339)
                                value_340 = _Cell("className")
                                _stmt_stack[-1].append(value_340)
                                value_341 = state.global_t2p_css_f4920eaf8ad852afd61fa35dcaa11ca8_70c06874c2.get()
                                _stmt_stack[-1].append(value_341)
                                value_342 = _Cell(value_341)
                                _stmt_stack[-1].append(value_342)
                                value_343 = _Cell("default")
                                _stmt_stack[-1].append(value_343)
                                value_344 = _Cell("css")
                                _stmt_stack[-1].append(value_344)
                                value_345 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_342, value_343, value_344)
                                _stmt_stack[-1].append(value_345)
                                value_346 = _Cell(value_345)
                                _stmt_stack[-1].append(value_346)
                                value_347 = _Cell("spinnerRotor")
                                _stmt_stack[-1].append(value_347)
                                value_348 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_346, value_347)
                                _stmt_stack[-1].append(value_348)
                                value_349 = _Cell(value_348)
                                _stmt_stack[-1].append(value_349)
                                value_350 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_339, value_340, value_349)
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
                                value_351 = _Vector([], 0)
                                local_t2p_l33235_486ccce858_351 = _roots.bind(_Cell(value_351))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_353 = _roots.keep(local_t2p_l33235_486ccce858_351)
                                value_354 = _Cell(value_353)
                                _stmt_stack[-1].append(value_354)
                                value_355 = _Cell("\n        ")
                                _stmt_stack[-1].append(value_355)
                                value_356 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAppendText_7406____1660082526(state, value_354, value_355)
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
                                value_357 = local_t2p_l33235_486ccce858_351.get()
                                _stmt_stack[-1].append(value_357)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_358 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                                        _stmt_stack[-1].append(value_358)
                                        value_359 = _Cell(value_358)
                                        _stmt_stack[-1].append(value_359)
                                        value_360 = _Cell("__moduleExports")
                                        _stmt_stack[-1].append(value_360)
                                        value_361 = _Cell("__moduleExports")
                                        _stmt_stack[-1].append(value_361)
                                        value_362 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_359, value_360, value_361)
                                        _stmt_stack[-1].append(value_362)
                                        local_t2p_l33236_3cc536a274_362 = value_362
                                        _roots.scopes[-1].append(local_t2p_l33236_3cc536a274_362)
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
                                        value_364 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                                        _stmt_stack[-1].append(value_364)
                                        value_365 = _Cell(value_364)
                                        _stmt_stack[-1].append(value_365)
                                        value_366 = _Cell("jsx")
                                        _stmt_stack[-1].append(value_366)
                                        value_367 = _Cell("react/jsx-runtime")
                                        _stmt_stack[-1].append(value_367)
                                        value_368 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_365, value_366, value_367)
                                        _stmt_stack[-1].append(value_368)
                                        local_t2p_l33237_137cffdba2_368 = value_368
                                        _roots.scopes[-1].append(local_t2p_l33237_137cffdba2_368)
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
                                        value_370 = "span"
                                        value_371 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_370,))
                                        local_t2p_l33238_5136c035d7_371 = value_371
                                        _roots.scopes[-1].append(local_t2p_l33238_5136c035d7_371)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_373 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                        _stmt_stack[-1].append(value_373)
                                        local_t2p_l33239_640dc4dcc4_373 = value_373
                                        _roots.scopes[-1].append(local_t2p_l33239_640dc4dcc4_373)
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
                                        value_375 = local_t2p_l33239_640dc4dcc4_373
                                        value_376 = _storage._copy_722c8d56560652(value_375, False)
                                        _stmt_stack[-1].append(value_376)
                                        value_377 = _Cell(value_376)
                                        _stmt_stack[-1].append(value_377)
                                        value_378 = _Cell("className")
                                        _stmt_stack[-1].append(value_378)
                                        value_379 = state.global_t2p_css_f4920eaf8ad852afd61fa35dcaa11ca8_70c06874c2.get()
                                        _stmt_stack[-1].append(value_379)
                                        value_380 = _Cell(value_379)
                                        _stmt_stack[-1].append(value_380)
                                        value_381 = _Cell("default")
                                        _stmt_stack[-1].append(value_381)
                                        value_382 = _Cell("css")
                                        _stmt_stack[-1].append(value_382)
                                        value_383 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_380, value_381, value_382)
                                        _stmt_stack[-1].append(value_383)
                                        value_384 = _Cell(value_383)
                                        _stmt_stack[-1].append(value_384)
                                        value_385 = _Cell("spinnerClip")
                                        _stmt_stack[-1].append(value_385)
                                        value_386 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_384, value_385)
                                        _stmt_stack[-1].append(value_386)
                                        value_387 = _Cell(value_386)
                                        _stmt_stack[-1].append(value_387)
                                        value_388 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_377, value_378, value_387)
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
                                        value_389 = local_t2p_l33239_640dc4dcc4_373
                                        value_390 = _storage._copy_722c8d56560652(value_389, False)
                                        _stmt_stack[-1].append(value_390)
                                        value_391 = _Cell(value_390)
                                        _stmt_stack[-1].append(value_391)
                                        value_392 = _Cell("data-side")
                                        _stmt_stack[-1].append(value_392)
                                        value_393 = _Cell("\"left\"")
                                        _stmt_stack[-1].append(value_393)
                                        value_394 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAttribute_6286____706e7143b5(state, value_393)
                                        _stmt_stack[-1].append(value_394)
                                        value_395 = _Cell(value_394)
                                        _stmt_stack[-1].append(value_395)
                                        value_396 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_391, value_392, value_395)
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
                                        value_397 = _Vector([], 0)
                                        local_t2p_l33240_f87566900f_397 = value_397
                                        _roots.scopes[-1].append(local_t2p_l33240_f87566900f_397)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_399 = local_t2p_l33240_f87566900f_397
                                        def value_400():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_401 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                                                    _stmt_stack[-1].append(value_401)
                                                    value_402 = _Cell(value_401)
                                                    _stmt_stack[-1].append(value_402)
                                                    value_403 = _Cell("__moduleExports")
                                                    _stmt_stack[-1].append(value_403)
                                                    value_404 = _Cell("__moduleExports")
                                                    _stmt_stack[-1].append(value_404)
                                                    value_405 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_402, value_403, value_404)
                                                    _stmt_stack[-1].append(value_405)
                                                    local_t2p_l33241_c90ec6e7ec_405 = value_405
                                                    _roots.scopes[-1].append(local_t2p_l33241_c90ec6e7ec_405)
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
                                                    value_407 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                                                    _stmt_stack[-1].append(value_407)
                                                    value_408 = _Cell(value_407)
                                                    _stmt_stack[-1].append(value_408)
                                                    value_409 = _Cell("jsx")
                                                    _stmt_stack[-1].append(value_409)
                                                    value_410 = _Cell("react/jsx-runtime")
                                                    _stmt_stack[-1].append(value_410)
                                                    value_411 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_408, value_409, value_410)
                                                    _stmt_stack[-1].append(value_411)
                                                    local_t2p_l33242_aeb55298eb_411 = value_411
                                                    _roots.scopes[-1].append(local_t2p_l33242_aeb55298eb_411)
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
                                                    value_413 = "span"
                                                    value_414 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_413,))
                                                    local_t2p_l33243_035639080b_414 = value_414
                                                    _roots.scopes[-1].append(local_t2p_l33243_035639080b_414)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_416 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                                    _stmt_stack[-1].append(value_416)
                                                    local_t2p_l33244_3822631752_416 = value_416
                                                    _roots.scopes[-1].append(local_t2p_l33244_3822631752_416)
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
                                                    value_418 = local_t2p_l33244_3822631752_416
                                                    value_419 = _storage._copy_722c8d56560652(value_418, False)
                                                    _stmt_stack[-1].append(value_419)
                                                    value_420 = _Cell(value_419)
                                                    _stmt_stack[-1].append(value_420)
                                                    value_421 = _Cell("className")
                                                    _stmt_stack[-1].append(value_421)
                                                    value_422 = state.global_t2p_css_f4920eaf8ad852afd61fa35dcaa11ca8_70c06874c2.get()
                                                    _stmt_stack[-1].append(value_422)
                                                    value_423 = _Cell(value_422)
                                                    _stmt_stack[-1].append(value_423)
                                                    value_424 = _Cell("default")
                                                    _stmt_stack[-1].append(value_424)
                                                    value_425 = _Cell("css")
                                                    _stmt_stack[-1].append(value_425)
                                                    value_426 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_423, value_424, value_425)
                                                    _stmt_stack[-1].append(value_426)
                                                    value_427 = _Cell(value_426)
                                                    _stmt_stack[-1].append(value_427)
                                                    value_428 = _Cell("spinnerArc")
                                                    _stmt_stack[-1].append(value_428)
                                                    value_429 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_427, value_428)
                                                    _stmt_stack[-1].append(value_429)
                                                    value_430 = _Cell(value_429)
                                                    _stmt_stack[-1].append(value_430)
                                                    value_431 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_420, value_421, value_430)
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
                                                    value_432 = _Vector([], 0)
                                                    local_t2p_l33245_11b92d0dcd_432 = value_432
                                                    _roots.scopes[-1].append(local_t2p_l33245_11b92d0dcd_432)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_434 = local_t2p_l33242_aeb55298eb_411
                                                value_435 = _storage._copy_722c8d56560652(value_434, False)
                                                _stmt_stack[-1].append(value_435)
                                                value_436 = _Cell(value_435)
                                                _stmt_stack[-1].append(value_436)
                                                value_437 = local_t2p_l33241_c90ec6e7ec_405
                                                value_438 = _storage._copy_722c8d56560652(value_437, False)
                                                _stmt_stack[-1].append(value_438)
                                                value_439 = _Cell(value_438)
                                                _stmt_stack[-1].append(value_439)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_440 = local_t2p_l33243_035639080b_414
                                                        value_441 = _storage._copy_722c8d56560652(value_440, False)
                                                        value_442 = _Cell(value_441)
                                                        value_443 = local_t2p_l33244_3822631752_416
                                                        value_444 = _storage._copy_722c8d56560652(value_443, False)
                                                        value_445 = _Cell(value_444)
                                                        value_446 = _Vector([value_442, value_445], 2)
                                                        local_t2p_l33246_9dc5c41fe8_446 = _roots.bind(_Cell(value_446))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_448 = _roots.keep(local_t2p_l33246_9dc5c41fe8_446)
                                                    value_449 = value_448
                                                value_450 = _Cell(value_449)
                                                _stmt_stack[-1].append(value_450)
                                                value_451 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_436, value_439, value_450)
                                                _stmt_stack[-1].append(value_451)
                                                value_452 = value_451
                                            return value_452
                                        value_453 = _roots.keep(value_400())
                                        value_454 = value_399.capacity
                                        try:
                                            value_399.cells.append(_Cell(value_453))
                                            value_455 = len(value_399.cells)
                                            value_399.capacity = value_454 if value_455 <= value_454 else max(value_455, max(1, value_454 * 2))
                                            if value_399.capacity != value_454:
                                                value_399.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    _stmt_stack.append([])
                                    try:
                                        value_456 = local_t2p_l33239_640dc4dcc4_373
                                        value_457 = _storage._copy_722c8d56560652(value_456, False)
                                        _stmt_stack[-1].append(value_457)
                                        value_458 = _Cell(value_457)
                                        _stmt_stack[-1].append(value_458)
                                        value_459 = _Cell("children")
                                        _stmt_stack[-1].append(value_459)
                                        value_460 = local_t2p_l33240_f87566900f_397
                                        if 0 < 0 or 0 >= len(value_460.cells):
                                            raise PortableFault(1, None)
                                        value_461 = value_460.cells[0].get()
                                        _stmt_stack[-1].append(value_461)
                                        value_462 = _storage._copy_722c8d56560652(value_461, False)
                                        _stmt_stack[-1].append(value_462)
                                        value_463 = _Cell(value_462)
                                        _stmt_stack[-1].append(value_463)
                                        value_464 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_458, value_459, value_463)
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
                                    value_465 = local_t2p_l33237_137cffdba2_368
                                    value_466 = _storage._copy_722c8d56560652(value_465, False)
                                    _stmt_stack[-1].append(value_466)
                                    value_467 = _Cell(value_466)
                                    _stmt_stack[-1].append(value_467)
                                    value_468 = local_t2p_l33236_3cc536a274_362
                                    value_469 = _storage._copy_722c8d56560652(value_468, False)
                                    _stmt_stack[-1].append(value_469)
                                    value_470 = _Cell(value_469)
                                    _stmt_stack[-1].append(value_470)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_471 = local_t2p_l33238_5136c035d7_371
                                            value_472 = _storage._copy_722c8d56560652(value_471, False)
                                            value_473 = _Cell(value_472)
                                            value_474 = local_t2p_l33239_640dc4dcc4_373
                                            value_475 = _storage._copy_722c8d56560652(value_474, False)
                                            value_476 = _Cell(value_475)
                                            value_477 = _Vector([value_473, value_476], 2)
                                            local_t2p_l33247_be298bedf7_477 = _roots.bind(_Cell(value_477))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_479 = _roots.keep(local_t2p_l33247_be298bedf7_477)
                                        value_480 = value_479
                                    value_481 = _Cell(value_480)
                                    _stmt_stack[-1].append(value_481)
                                    value_482 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_467, value_470, value_481)
                                    _stmt_stack[-1].append(value_482)
                                    value_483 = value_482
                                value_484 = value_357.capacity
                                try:
                                    value_357.cells.append(_Cell(value_483))
                                    value_485 = len(value_357.cells)
                                    value_357.capacity = value_484 if value_485 <= value_484 else max(value_485, max(1, value_484 * 2))
                                    if value_357.capacity != value_484:
                                        value_357.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                            _stmt_stack.append([])
                            try:
                                value_486 = _roots.keep(local_t2p_l33235_486ccce858_351)
                                value_487 = _Cell(value_486)
                                _stmt_stack[-1].append(value_487)
                                value_488 = _Cell("\n        ")
                                _stmt_stack[-1].append(value_488)
                                value_489 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAppendText_7406____1660082526(state, value_487, value_488)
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
                                value_490 = local_t2p_l33235_486ccce858_351.get()
                                _stmt_stack[-1].append(value_490)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_491 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                                        _stmt_stack[-1].append(value_491)
                                        value_492 = _Cell(value_491)
                                        _stmt_stack[-1].append(value_492)
                                        value_493 = _Cell("__moduleExports")
                                        _stmt_stack[-1].append(value_493)
                                        value_494 = _Cell("__moduleExports")
                                        _stmt_stack[-1].append(value_494)
                                        value_495 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_492, value_493, value_494)
                                        _stmt_stack[-1].append(value_495)
                                        local_t2p_l33248_3d6a1c5eea_495 = value_495
                                        _roots.scopes[-1].append(local_t2p_l33248_3d6a1c5eea_495)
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
                                        value_497 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                                        _stmt_stack[-1].append(value_497)
                                        value_498 = _Cell(value_497)
                                        _stmt_stack[-1].append(value_498)
                                        value_499 = _Cell("jsx")
                                        _stmt_stack[-1].append(value_499)
                                        value_500 = _Cell("react/jsx-runtime")
                                        _stmt_stack[-1].append(value_500)
                                        value_501 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_498, value_499, value_500)
                                        _stmt_stack[-1].append(value_501)
                                        local_t2p_l33249_4b9ae59466_501 = value_501
                                        _roots.scopes[-1].append(local_t2p_l33249_4b9ae59466_501)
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
                                        value_503 = "span"
                                        value_504 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_503,))
                                        local_t2p_l33250_219a2fb22a_504 = value_504
                                        _roots.scopes[-1].append(local_t2p_l33250_219a2fb22a_504)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_506 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                        _stmt_stack[-1].append(value_506)
                                        local_t2p_l33251_1fce45d622_506 = value_506
                                        _roots.scopes[-1].append(local_t2p_l33251_1fce45d622_506)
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
                                        value_508 = local_t2p_l33251_1fce45d622_506
                                        value_509 = _storage._copy_722c8d56560652(value_508, False)
                                        _stmt_stack[-1].append(value_509)
                                        value_510 = _Cell(value_509)
                                        _stmt_stack[-1].append(value_510)
                                        value_511 = _Cell("className")
                                        _stmt_stack[-1].append(value_511)
                                        value_512 = state.global_t2p_css_f4920eaf8ad852afd61fa35dcaa11ca8_70c06874c2.get()
                                        _stmt_stack[-1].append(value_512)
                                        value_513 = _Cell(value_512)
                                        _stmt_stack[-1].append(value_513)
                                        value_514 = _Cell("default")
                                        _stmt_stack[-1].append(value_514)
                                        value_515 = _Cell("css")
                                        _stmt_stack[-1].append(value_515)
                                        value_516 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_513, value_514, value_515)
                                        _stmt_stack[-1].append(value_516)
                                        value_517 = _Cell(value_516)
                                        _stmt_stack[-1].append(value_517)
                                        value_518 = _Cell("spinnerClip")
                                        _stmt_stack[-1].append(value_518)
                                        value_519 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_517, value_518)
                                        _stmt_stack[-1].append(value_519)
                                        value_520 = _Cell(value_519)
                                        _stmt_stack[-1].append(value_520)
                                        value_521 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_510, value_511, value_520)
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
                                        value_522 = local_t2p_l33251_1fce45d622_506
                                        value_523 = _storage._copy_722c8d56560652(value_522, False)
                                        _stmt_stack[-1].append(value_523)
                                        value_524 = _Cell(value_523)
                                        _stmt_stack[-1].append(value_524)
                                        value_525 = _Cell("data-side")
                                        _stmt_stack[-1].append(value_525)
                                        value_526 = _Cell("\"right\"")
                                        _stmt_stack[-1].append(value_526)
                                        value_527 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAttribute_6286____706e7143b5(state, value_526)
                                        _stmt_stack[-1].append(value_527)
                                        value_528 = _Cell(value_527)
                                        _stmt_stack[-1].append(value_528)
                                        value_529 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_524, value_525, value_528)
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
                                        value_530 = _Vector([], 0)
                                        local_t2p_l33252_ae1d0ff503_530 = value_530
                                        _roots.scopes[-1].append(local_t2p_l33252_ae1d0ff503_530)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_532 = local_t2p_l33252_ae1d0ff503_530
                                        def value_533():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_534 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                                                    _stmt_stack[-1].append(value_534)
                                                    value_535 = _Cell(value_534)
                                                    _stmt_stack[-1].append(value_535)
                                                    value_536 = _Cell("__moduleExports")
                                                    _stmt_stack[-1].append(value_536)
                                                    value_537 = _Cell("__moduleExports")
                                                    _stmt_stack[-1].append(value_537)
                                                    value_538 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_535, value_536, value_537)
                                                    _stmt_stack[-1].append(value_538)
                                                    local_t2p_l33253_c723623b0d_538 = value_538
                                                    _roots.scopes[-1].append(local_t2p_l33253_c723623b0d_538)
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
                                                    value_540 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                                                    _stmt_stack[-1].append(value_540)
                                                    value_541 = _Cell(value_540)
                                                    _stmt_stack[-1].append(value_541)
                                                    value_542 = _Cell("jsx")
                                                    _stmt_stack[-1].append(value_542)
                                                    value_543 = _Cell("react/jsx-runtime")
                                                    _stmt_stack[-1].append(value_543)
                                                    value_544 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_541, value_542, value_543)
                                                    _stmt_stack[-1].append(value_544)
                                                    local_t2p_l33254_381e3cc7ee_544 = value_544
                                                    _roots.scopes[-1].append(local_t2p_l33254_381e3cc7ee_544)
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
                                                    value_546 = "span"
                                                    value_547 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_546,))
                                                    local_t2p_l33255_a600bdd3a1_547 = value_547
                                                    _roots.scopes[-1].append(local_t2p_l33255_a600bdd3a1_547)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_549 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                                    _stmt_stack[-1].append(value_549)
                                                    local_t2p_l33256_042c162159_549 = value_549
                                                    _roots.scopes[-1].append(local_t2p_l33256_042c162159_549)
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
                                                    value_551 = local_t2p_l33256_042c162159_549
                                                    value_552 = _storage._copy_722c8d56560652(value_551, False)
                                                    _stmt_stack[-1].append(value_552)
                                                    value_553 = _Cell(value_552)
                                                    _stmt_stack[-1].append(value_553)
                                                    value_554 = _Cell("className")
                                                    _stmt_stack[-1].append(value_554)
                                                    value_555 = state.global_t2p_css_f4920eaf8ad852afd61fa35dcaa11ca8_70c06874c2.get()
                                                    _stmt_stack[-1].append(value_555)
                                                    value_556 = _Cell(value_555)
                                                    _stmt_stack[-1].append(value_556)
                                                    value_557 = _Cell("default")
                                                    _stmt_stack[-1].append(value_557)
                                                    value_558 = _Cell("css")
                                                    _stmt_stack[-1].append(value_558)
                                                    value_559 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_556, value_557, value_558)
                                                    _stmt_stack[-1].append(value_559)
                                                    value_560 = _Cell(value_559)
                                                    _stmt_stack[-1].append(value_560)
                                                    value_561 = _Cell("spinnerArc")
                                                    _stmt_stack[-1].append(value_561)
                                                    value_562 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_560, value_561)
                                                    _stmt_stack[-1].append(value_562)
                                                    value_563 = _Cell(value_562)
                                                    _stmt_stack[-1].append(value_563)
                                                    value_564 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_553, value_554, value_563)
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
                                                    value_565 = _Vector([], 0)
                                                    local_t2p_l33257_ffe02644b0_565 = value_565
                                                    _roots.scopes[-1].append(local_t2p_l33257_ffe02644b0_565)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_567 = local_t2p_l33254_381e3cc7ee_544
                                                value_568 = _storage._copy_722c8d56560652(value_567, False)
                                                _stmt_stack[-1].append(value_568)
                                                value_569 = _Cell(value_568)
                                                _stmt_stack[-1].append(value_569)
                                                value_570 = local_t2p_l33253_c723623b0d_538
                                                value_571 = _storage._copy_722c8d56560652(value_570, False)
                                                _stmt_stack[-1].append(value_571)
                                                value_572 = _Cell(value_571)
                                                _stmt_stack[-1].append(value_572)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_573 = local_t2p_l33255_a600bdd3a1_547
                                                        value_574 = _storage._copy_722c8d56560652(value_573, False)
                                                        value_575 = _Cell(value_574)
                                                        value_576 = local_t2p_l33256_042c162159_549
                                                        value_577 = _storage._copy_722c8d56560652(value_576, False)
                                                        value_578 = _Cell(value_577)
                                                        value_579 = _Vector([value_575, value_578], 2)
                                                        local_t2p_l33258_4c7cb0e6dc_579 = _roots.bind(_Cell(value_579))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_581 = _roots.keep(local_t2p_l33258_4c7cb0e6dc_579)
                                                    value_582 = value_581
                                                value_583 = _Cell(value_582)
                                                _stmt_stack[-1].append(value_583)
                                                value_584 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_569, value_572, value_583)
                                                _stmt_stack[-1].append(value_584)
                                                value_585 = value_584
                                            return value_585
                                        value_586 = _roots.keep(value_533())
                                        value_587 = value_532.capacity
                                        try:
                                            value_532.cells.append(_Cell(value_586))
                                            value_588 = len(value_532.cells)
                                            value_532.capacity = value_587 if value_588 <= value_587 else max(value_588, max(1, value_587 * 2))
                                            if value_532.capacity != value_587:
                                                value_532.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    _stmt_stack.append([])
                                    try:
                                        value_589 = local_t2p_l33251_1fce45d622_506
                                        value_590 = _storage._copy_722c8d56560652(value_589, False)
                                        _stmt_stack[-1].append(value_590)
                                        value_591 = _Cell(value_590)
                                        _stmt_stack[-1].append(value_591)
                                        value_592 = _Cell("children")
                                        _stmt_stack[-1].append(value_592)
                                        value_593 = local_t2p_l33252_ae1d0ff503_530
                                        if 0 < 0 or 0 >= len(value_593.cells):
                                            raise PortableFault(1, None)
                                        value_594 = value_593.cells[0].get()
                                        _stmt_stack[-1].append(value_594)
                                        value_595 = _storage._copy_722c8d56560652(value_594, False)
                                        _stmt_stack[-1].append(value_595)
                                        value_596 = _Cell(value_595)
                                        _stmt_stack[-1].append(value_596)
                                        value_597 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_591, value_592, value_596)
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
                                    value_598 = local_t2p_l33249_4b9ae59466_501
                                    value_599 = _storage._copy_722c8d56560652(value_598, False)
                                    _stmt_stack[-1].append(value_599)
                                    value_600 = _Cell(value_599)
                                    _stmt_stack[-1].append(value_600)
                                    value_601 = local_t2p_l33248_3d6a1c5eea_495
                                    value_602 = _storage._copy_722c8d56560652(value_601, False)
                                    _stmt_stack[-1].append(value_602)
                                    value_603 = _Cell(value_602)
                                    _stmt_stack[-1].append(value_603)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_604 = local_t2p_l33250_219a2fb22a_504
                                            value_605 = _storage._copy_722c8d56560652(value_604, False)
                                            value_606 = _Cell(value_605)
                                            value_607 = local_t2p_l33251_1fce45d622_506
                                            value_608 = _storage._copy_722c8d56560652(value_607, False)
                                            value_609 = _Cell(value_608)
                                            value_610 = _Vector([value_606, value_609], 2)
                                            local_t2p_l33259_276637eef3_610 = _roots.bind(_Cell(value_610))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_612 = _roots.keep(local_t2p_l33259_276637eef3_610)
                                        value_613 = value_612
                                    value_614 = _Cell(value_613)
                                    _stmt_stack[-1].append(value_614)
                                    value_615 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_600, value_603, value_614)
                                    _stmt_stack[-1].append(value_615)
                                    value_616 = value_615
                                value_617 = value_490.capacity
                                try:
                                    value_490.cells.append(_Cell(value_616))
                                    value_618 = len(value_490.cells)
                                    value_490.capacity = value_617 if value_618 <= value_617 else max(value_618, max(1, value_617 * 2))
                                    if value_490.capacity != value_617:
                                        value_490.owner = object()
                                except (MemoryError, OverflowError):
                                    raise PortableFault(1, None)
                            _stmt_stack.append([])
                            try:
                                value_619 = _roots.keep(local_t2p_l33235_486ccce858_351)
                                value_620 = _Cell(value_619)
                                _stmt_stack[-1].append(value_620)
                                value_621 = _Cell("\n      ")
                                _stmt_stack[-1].append(value_621)
                                value_622 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAppendText_7406____1660082526(state, value_620, value_621)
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
                                value_623 = local_t2p_l33234_b01da57cca_335
                                value_624 = _storage._copy_722c8d56560652(value_623, False)
                                _stmt_stack[-1].append(value_624)
                                value_625 = _Cell(value_624)
                                _stmt_stack[-1].append(value_625)
                                value_626 = _Cell("children")
                                _stmt_stack[-1].append(value_626)
                                value_627 = _roots.keep(local_t2p_l33235_486ccce858_351)
                                value_628 = _Cell(value_627)
                                _stmt_stack[-1].append(value_628)
                                value_629 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_628)
                                _stmt_stack[-1].append(value_629)
                                value_630 = _Cell(value_629)
                                _stmt_stack[-1].append(value_630)
                                value_631 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_625, value_626, value_630)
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
                            value_632 = local_t2p_l33232_ef62c5eaa8_330
                            value_633 = _storage._copy_722c8d56560652(value_632, False)
                            _stmt_stack[-1].append(value_633)
                            value_634 = _Cell(value_633)
                            _stmt_stack[-1].append(value_634)
                            value_635 = local_t2p_l33231_c942d6aa62_324
                            value_636 = _storage._copy_722c8d56560652(value_635, False)
                            _stmt_stack[-1].append(value_636)
                            value_637 = _Cell(value_636)
                            _stmt_stack[-1].append(value_637)
                            with _roots.heap.scope_context:
                                try:
                                    value_638 = local_t2p_l33233_4f544e8b66_333
                                    value_639 = _storage._copy_722c8d56560652(value_638, False)
                                    value_640 = _Cell(value_639)
                                    value_641 = local_t2p_l33234_b01da57cca_335
                                    value_642 = _storage._copy_722c8d56560652(value_641, False)
                                    value_643 = _Cell(value_642)
                                    value_644 = _Vector([value_640, value_643], 2)
                                    local_t2p_l33260_41c1f36896_644 = _roots.bind(_Cell(value_644))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_646 = _roots.keep(local_t2p_l33260_41c1f36896_644)
                                value_647 = value_646
                            value_648 = _Cell(value_647)
                            _stmt_stack[-1].append(value_648)
                            value_649 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_634, value_637, value_648)
                            _stmt_stack[-1].append(value_649)
                            value_650 = value_649
                        value_651 = value_319.capacity
                        try:
                            value_319.cells.append(_Cell(value_650))
                            value_652 = len(value_319.cells)
                            value_319.capacity = value_651 if value_652 <= value_651 else max(value_652, max(1, value_651 * 2))
                            if value_319.capacity != value_651:
                                value_319.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    _stmt_stack.append([])
                    try:
                        value_653 = _roots.keep(local_t2p_l33224_4e9a66c064_254)
                        value_654 = _Cell(value_653)
                        _stmt_stack[-1].append(value_654)
                        value_655 = _Cell("\n    ")
                        _stmt_stack[-1].append(value_655)
                        value_656 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAppendText_7406____1660082526(state, value_654, value_655)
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
                        value_657 = local_t2p_l33222_751148e710_184
                        value_658 = _storage._copy_722c8d56560652(value_657, False)
                        _stmt_stack[-1].append(value_658)
                        value_659 = _Cell(value_658)
                        _stmt_stack[-1].append(value_659)
                        value_660 = _Cell("children")
                        _stmt_stack[-1].append(value_660)
                        value_661 = _roots.keep(local_t2p_l33224_4e9a66c064_254)
                        value_662 = _Cell(value_661)
                        _stmt_stack[-1].append(value_662)
                        value_663 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_662)
                        _stmt_stack[-1].append(value_663)
                        value_664 = _Cell(value_663)
                        _stmt_stack[-1].append(value_664)
                        value_665 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_659, value_660, value_664)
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
                    value_666 = local_t2p_l33220_d236cd52e5_179
                    value_667 = _storage._copy_722c8d56560652(value_666, False)
                    _stmt_stack[-1].append(value_667)
                    value_668 = _Cell(value_667)
                    _stmt_stack[-1].append(value_668)
                    value_669 = local_t2p_l33219_c42b05d91d_173
                    value_670 = _storage._copy_722c8d56560652(value_669, False)
                    _stmt_stack[-1].append(value_670)
                    value_671 = _Cell(value_670)
                    _stmt_stack[-1].append(value_671)
                    with _roots.heap.scope_context:
                        try:
                            value_672 = local_t2p_l33221_201aa88f12_182
                            value_673 = _storage._copy_722c8d56560652(value_672, False)
                            value_674 = _Cell(value_673)
                            value_675 = local_t2p_l33222_751148e710_184
                            value_676 = _storage._copy_722c8d56560652(value_675, False)
                            value_677 = _Cell(value_676)
                            value_678 = _Vector([value_674, value_677], 2)
                            local_t2p_l33261_4a54e6f877_678 = _roots.bind(_Cell(value_678))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_680 = _roots.keep(local_t2p_l33261_4a54e6f877_678)
                        value_681 = value_680
                    value_682 = _Cell(value_681)
                    _stmt_stack[-1].append(value_682)
                    value_683 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_668, value_671, value_682)
                    _stmt_stack[-1].append(value_683)
                    value_684 = value_683
                _roots.operands[0].append(value_684)
                return value_684
            try:
                value_685 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_685)
                return value_685
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_client_3ffe353bf1 = False
def fn_packages_client_ui_primitives_src_client_3ffe353bf1(state, local_t2p_l33262_c7f88ff2cb_0, local_t2p_l33263_dd5046d146_1, local_t2p_l33264_5fd95c27ed_2, local_t2p_l33265_9bf9d23888_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_3ffe353bf1"
    global _linked_fn_packages_client_ui_primitives_src_client_3ffe353bf1, unit_185a29e739ab, unit_232313f05355, unit_54c15ed27d95, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_8b67329c2df2, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d0941e90767a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_3ffe353bf1:
        from harness._translated.units.packages.client.ui_primitives.src.client import StateDot_module_8548aa95d3 as unit_185a29e739ab
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_react.units import jsx_runtime_f863ed3915 as unit_54c15ed27d95
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import jsx_25e8e43c2a as unit_8b67329c2df2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_clsx.units.dist import clsx_b905da9638 as unit_d0941e90767a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_3ffe353bf1 = True
    with state._heap.frame(state, (local_t2p_l33262_c7f88ff2cb_0, local_t2p_l33263_dd5046d146_1, local_t2p_l33264_5fd95c27ed_2, local_t2p_l33265_9bf9d23888_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l33265_9bf9d23888_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l33266_114db0e58f_8 = value_8
                _roots.scopes[-1].append(local_t2p_l33266_114db0e58f_8)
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
                value_10 = local_t2p_l33266_114db0e58f_8
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("state")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l33267_2b21fcb20a_14 = _roots.bind(_Cell(value_14))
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
                value_16 = local_t2p_l33266_114db0e58f_8
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("size")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l33268_dc79cd336c_20 = value_20
                _roots.scopes[-1].append(local_t2p_l33268_dc79cd336c_20)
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
                value_22 = local_t2p_l33266_114db0e58f_8
                value_23 = _storage._copy_722c8d56560652(value_22, False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("className")
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l33269_cdae605cbf_26 = value_26
                _roots.scopes[-1].append(local_t2p_l33269_cdae605cbf_26)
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
                        value_28 = local_t2p_l33266_114db0e58f_8
                        value_29 = _storage._copy_722c8d56560652(value_28, False)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell("appearance")
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_30, value_31)
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l33270_f9f96fe05e_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l33270_f9f96fe05e_32)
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
                    value_34 = local_t2p_l33270_f9f96fe05e_32
                    value_35 = _storage._copy_722c8d56560652(value_34, False)
                    _stmt_stack[-1].append(value_35)
                    value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_36)
                    value_37 = _storage._equal_722c8d56560652(value_35, value_36)
                    if value_37:
                        value_39 = "dot"
                        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
                        _stmt_stack[-1].append(value_40)
                        value_38 = value_40
                    else:
                        value_41 = local_t2p_l33270_f9f96fe05e_32
                        value_42 = _storage._copy_722c8d56560652(value_41, False)
                        _stmt_stack[-1].append(value_42)
                        value_38 = value_42
                    value_43 = _roots.keep(value_38)
                local_t2p_l33271_fb38ea36f9_43 = value_43
                _roots.scopes[-1].append(local_t2p_l33271_fb38ea36f9_43)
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
                value_45 = _Cell("edge")
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(False)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_45, value_46)
                _stmt_stack[-1].append(value_47)
                local_t2p_l33272_26ebfb6178_47 = _roots.bind(_Cell(value_47))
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
                value_49 = local_t2p_l33272_26ebfb6178_47.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                with _roots.heap.scope_context:
                    try:
                        value_51 = local_t2p_l33268_dc79cd336c_20
                        value_52 = _storage._copy_722c8d56560652(value_51, False)
                        local_t2p_l33273_c198c2a1b8_52 = value_52
                        _roots.scopes[-1].append(local_t2p_l33273_c198c2a1b8_52)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_54 = local_t2p_l33273_c198c2a1b8_52
                    value_55 = _storage._read_tag_722c8d56560652(value_54, _roots.operands[-1])
                    value_56 = value_55 == 0
                    value_57 = value_56
                    if not value_56:
                        value_58 = local_t2p_l33273_c198c2a1b8_52
                        value_59 = _storage._read_tag_722c8d56560652(value_58, _roots.operands[-1])
                        value_60 = value_59 == 1
                        value_57 = value_60
                    if value_57:
                        value_62 = local_t2p_l33267_2b21fcb20a_14.get()
                        _stmt_stack[-1].append(value_62)
                        value_63 = _storage._copy_722c8d56560652(value_62, False)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = "ongoing"
                        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_64, value_67)
                        value_69 = value_68
                        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_69,))
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_71)
                        if value_72:
                            value_74 = 14.0
                            value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_74,))
                            _stmt_stack[-1].append(value_75)
                            value_73 = value_75
                        else:
                            value_76 = 10.0
                            value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_76,))
                            _stmt_stack[-1].append(value_77)
                            value_73 = value_77
                        value_61 = value_73
                    else:
                        value_78 = local_t2p_l33273_c198c2a1b8_52
                        value_79 = _storage._copy_722c8d56560652(value_78, False)
                        _stmt_stack[-1].append(value_79)
                        value_61 = value_79
                    value_80 = _roots.keep(value_61)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_50, value_81)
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
                value_83 = local_t2p_l33267_2b21fcb20a_14.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _storage._copy_722c8d56560652(value_83, False)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = "ongoing"
                value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_85, value_88)
                value_90 = value_89
                value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_90,))
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_92)
                if value_93:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_94 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                                _stmt_stack[-1].append(value_94)
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = _Cell("__moduleExports")
                                _stmt_stack[-1].append(value_96)
                                value_97 = _Cell("__moduleExports")
                                _stmt_stack[-1].append(value_97)
                                value_98 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_95, value_96, value_97)
                                _stmt_stack[-1].append(value_98)
                                local_t2p_l33274_4723e9533f_98 = value_98
                                _roots.scopes[-1].append(local_t2p_l33274_4723e9533f_98)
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
                                value_100 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                                _stmt_stack[-1].append(value_100)
                                value_101 = _Cell(value_100)
                                _stmt_stack[-1].append(value_101)
                                value_102 = _Cell("jsx")
                                _stmt_stack[-1].append(value_102)
                                value_103 = _Cell("react/jsx-runtime")
                                _stmt_stack[-1].append(value_103)
                                value_104 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_101, value_102, value_103)
                                _stmt_stack[-1].append(value_104)
                                local_t2p_l33275_24ab86c41b_104 = value_104
                                _roots.scopes[-1].append(local_t2p_l33275_24ab86c41b_104)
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
                                value_106 = _Cell("packages_client_ui_primitives_src_client_StateDot_tsx:1038")
                                _stmt_stack[-1].append(value_106)
                                value_107 = _Cell("OngoingLoader")
                                _stmt_stack[-1].append(value_107)
                                value_108 = _Cell(1.0)
                                _stmt_stack[-1].append(value_108)
                                value_109 = _Cell("")
                                _stmt_stack[-1].append(value_109)
                                value_110 = _Cell(True)
                                _stmt_stack[-1].append(value_110)
                                value_111 = _Cell(True)
                                _stmt_stack[-1].append(value_111)
                                def value_112():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return fn_packages_client_ui_primitives_src_client_4e8a271077(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_112()
                                    return _Function(fn_packages_client_ui_primitives_src_client_4e8a271077, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_4e8a271077), (state, ))
                                value_113 = _roots.keep(value_112())
                                value_114 = _Cell(value_113)
                                _stmt_stack[-1].append(value_114)
                                value_115 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, value_106, value_107, value_108, value_109, value_110, value_111, value_114)
                                _stmt_stack[-1].append(value_115)
                                local_t2p_l33276_3055c527ea_115 = value_115
                                _roots.scopes[-1].append(local_t2p_l33276_3055c527ea_115)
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
                                value_117 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                _stmt_stack[-1].append(value_117)
                                local_t2p_l33277_98eaf28416_117 = value_117
                                _roots.scopes[-1].append(local_t2p_l33277_98eaf28416_117)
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
                                value_119 = local_t2p_l33277_98eaf28416_117
                                value_120 = _storage._copy_722c8d56560652(value_119, False)
                                _stmt_stack[-1].append(value_120)
                                value_121 = _Cell(value_120)
                                _stmt_stack[-1].append(value_121)
                                value_122 = _Cell("edge")
                                _stmt_stack[-1].append(value_122)
                                value_123 = local_t2p_l33272_26ebfb6178_47.get()
                                _stmt_stack[-1].append(value_123)
                                value_124 = _Cell(value_123)
                                _stmt_stack[-1].append(value_124)
                                value_125 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_124)
                                _stmt_stack[-1].append(value_125)
                                value_126 = _Cell(value_125)
                                _stmt_stack[-1].append(value_126)
                                value_127 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_121, value_122, value_126)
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
                                value_128 = local_t2p_l33277_98eaf28416_117
                                value_129 = _storage._copy_722c8d56560652(value_128, False)
                                _stmt_stack[-1].append(value_129)
                                value_130 = _Cell(value_129)
                                _stmt_stack[-1].append(value_130)
                                value_131 = _Cell("className")
                                _stmt_stack[-1].append(value_131)
                                value_132 = local_t2p_l33269_cdae605cbf_26
                                value_133 = _storage._copy_722c8d56560652(value_132, False)
                                _stmt_stack[-1].append(value_133)
                                value_134 = _Cell(value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_130, value_131, value_134)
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
                                value_136 = _Vector([], 0)
                                local_t2p_l33278_972a44a239_136 = value_136
                                _roots.scopes[-1].append(local_t2p_l33278_972a44a239_136)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_138 = local_t2p_l33275_24ab86c41b_104
                            value_139 = _storage._copy_722c8d56560652(value_138, False)
                            _stmt_stack[-1].append(value_139)
                            value_140 = _Cell(value_139)
                            _stmt_stack[-1].append(value_140)
                            value_141 = local_t2p_l33274_4723e9533f_98
                            value_142 = _storage._copy_722c8d56560652(value_141, False)
                            _stmt_stack[-1].append(value_142)
                            value_143 = _Cell(value_142)
                            _stmt_stack[-1].append(value_143)
                            with _roots.heap.scope_context:
                                try:
                                    value_144 = local_t2p_l33276_3055c527ea_115
                                    value_145 = _storage._copy_722c8d56560652(value_144, False)
                                    value_146 = _Cell(value_145)
                                    value_147 = local_t2p_l33277_98eaf28416_117
                                    value_148 = _storage._copy_722c8d56560652(value_147, False)
                                    value_149 = _Cell(value_148)
                                    value_150 = _Vector([value_146, value_149], 2)
                                    local_t2p_l33279_1ee4624fa1_150 = _roots.bind(_Cell(value_150))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_152 = _roots.keep(local_t2p_l33279_1ee4624fa1_150)
                                value_153 = value_152
                            value_154 = _Cell(value_153)
                            _stmt_stack[-1].append(value_154)
                            value_155 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_140, value_143, value_154)
                            _stmt_stack[-1].append(value_155)
                            value_156 = value_155
                        _roots.operands[0].append(value_156)
                        return value_156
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
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_157 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                        _stmt_stack[-1].append(value_157)
                        value_158 = _Cell(value_157)
                        _stmt_stack[-1].append(value_158)
                        value_159 = _Cell("__moduleExports")
                        _stmt_stack[-1].append(value_159)
                        value_160 = _Cell("__moduleExports")
                        _stmt_stack[-1].append(value_160)
                        value_161 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_158, value_159, value_160)
                        _stmt_stack[-1].append(value_161)
                        local_t2p_l33280_3e680427a9_161 = value_161
                        _roots.scopes[-1].append(local_t2p_l33280_3e680427a9_161)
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
                        value_163 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                        _stmt_stack[-1].append(value_163)
                        value_164 = _Cell(value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = _Cell("jsx")
                        _stmt_stack[-1].append(value_165)
                        value_166 = _Cell("react/jsx-runtime")
                        _stmt_stack[-1].append(value_166)
                        value_167 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_164, value_165, value_166)
                        _stmt_stack[-1].append(value_167)
                        local_t2p_l33281_4b6c68da56_167 = value_167
                        _roots.scopes[-1].append(local_t2p_l33281_4b6c68da56_167)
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
                        value_169 = "span"
                        value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_169,))
                        local_t2p_l33282_5543a1fbb1_170 = value_170
                        _roots.scopes[-1].append(local_t2p_l33282_5543a1fbb1_170)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_172 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        _stmt_stack[-1].append(value_172)
                        local_t2p_l33283_7da1b165d1_172 = value_172
                        _roots.scopes[-1].append(local_t2p_l33283_7da1b165d1_172)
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
                        value_174 = local_t2p_l33283_7da1b165d1_172
                        value_175 = _storage._copy_722c8d56560652(value_174, False)
                        _stmt_stack[-1].append(value_175)
                        value_176 = _Cell(value_175)
                        _stmt_stack[-1].append(value_176)
                        value_177 = _Cell("className")
                        _stmt_stack[-1].append(value_177)
                        value_178 = state.global____npm_cache_packages_7989b441606d52b056_9c6841c317.get()
                        _stmt_stack[-1].append(value_178)
                        value_179 = _Cell(value_178)
                        _stmt_stack[-1].append(value_179)
                        value_180 = _Cell("default")
                        _stmt_stack[-1].append(value_180)
                        value_181 = _Cell("clsx")
                        _stmt_stack[-1].append(value_181)
                        value_182 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_179, value_180, value_181)
                        _stmt_stack[-1].append(value_182)
                        value_183 = _Cell(value_182)
                        _stmt_stack[-1].append(value_183)
                        value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_184)
                        value_185 = _Cell(value_184)
                        _stmt_stack[-1].append(value_185)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_186 = local_t2p_l33271_fb38ea36f9_43
                                value_187 = _storage._copy_722c8d56560652(value_186, False)
                                _stmt_stack[-1].append(value_187)
                                value_188 = _Cell(value_187)
                                _stmt_stack[-1].append(value_188)
                                value_189 = "step"
                                value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_189,))
                                _stmt_stack[-1].append(value_190)
                                value_191 = _Cell(value_190)
                                _stmt_stack[-1].append(value_191)
                                value_192 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_188, value_191)
                                value_193 = value_192
                                value_194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_193,))
                                _stmt_stack[-1].append(value_194)
                                value_195 = _Cell(value_194)
                                _stmt_stack[-1].append(value_195)
                                value_196 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_195)
                                if value_196:
                                    value_198 = state.global_t2p_css_f4920eaf8ad852afd61fa35dcaa11ca8_70c06874c2.get()
                                    _stmt_stack[-1].append(value_198)
                                    value_199 = _Cell(value_198)
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = _Cell("default")
                                    _stmt_stack[-1].append(value_200)
                                    value_201 = _Cell("css")
                                    _stmt_stack[-1].append(value_201)
                                    value_202 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_199, value_200, value_201)
                                    _stmt_stack[-1].append(value_202)
                                    value_203 = _Cell(value_202)
                                    _stmt_stack[-1].append(value_203)
                                    value_204 = _Cell("step")
                                    _stmt_stack[-1].append(value_204)
                                    value_205 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_203, value_204)
                                    _stmt_stack[-1].append(value_205)
                                    value_197 = value_205
                                else:
                                    value_206 = state.global_t2p_css_f4920eaf8ad852afd61fa35dcaa11ca8_70c06874c2.get()
                                    _stmt_stack[-1].append(value_206)
                                    value_207 = _Cell(value_206)
                                    _stmt_stack[-1].append(value_207)
                                    value_208 = _Cell("default")
                                    _stmt_stack[-1].append(value_208)
                                    value_209 = _Cell("css")
                                    _stmt_stack[-1].append(value_209)
                                    value_210 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_207, value_208, value_209)
                                    _stmt_stack[-1].append(value_210)
                                    value_211 = _Cell(value_210)
                                    _stmt_stack[-1].append(value_211)
                                    value_212 = _Cell("dot")
                                    _stmt_stack[-1].append(value_212)
                                    value_213 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_211, value_212)
                                    _stmt_stack[-1].append(value_213)
                                    value_197 = value_213
                                value_214 = _Cell(value_197)
                                _stmt_stack[-1].append(value_214)
                                value_215 = local_t2p_l33269_cdae605cbf_26
                                value_216 = _storage._copy_722c8d56560652(value_215, False)
                                _stmt_stack[-1].append(value_216)
                                value_217 = _Cell(value_216)
                                _stmt_stack[-1].append(value_217)
                                value_218 = _roots.keep(_Vector([value_214, value_217], 2))
                                local_t2p_l33284_ccae92a734_218 = _roots.bind(_Cell(value_218))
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
                            value_220 = _roots.keep(local_t2p_l33284_ccae92a734_218)
                            value_221 = value_220
                        value_222 = _Cell(value_221)
                        _stmt_stack[-1].append(value_222)
                        value_223 = _Cell("clsx")
                        _stmt_stack[-1].append(value_223)
                        value_224 = _Cell(True)
                        _stmt_stack[-1].append(value_224)
                        value_225 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_183, value_185, value_222, value_223, value_224)
                        _stmt_stack[-1].append(value_225)
                        value_226 = _Cell(value_225)
                        _stmt_stack[-1].append(value_226)
                        value_227 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_176, value_177, value_226)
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
                        value_228 = local_t2p_l33283_7da1b165d1_172
                        value_229 = _storage._copy_722c8d56560652(value_228, False)
                        _stmt_stack[-1].append(value_229)
                        value_230 = _Cell(value_229)
                        _stmt_stack[-1].append(value_230)
                        value_231 = _Cell("data-state")
                        _stmt_stack[-1].append(value_231)
                        value_232 = local_t2p_l33267_2b21fcb20a_14.get()
                        _stmt_stack[-1].append(value_232)
                        value_233 = _storage._copy_722c8d56560652(value_232, False)
                        _stmt_stack[-1].append(value_233)
                        value_234 = _Cell(value_233)
                        _stmt_stack[-1].append(value_234)
                        value_235 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_230, value_231, value_234)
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
                        value_236 = local_t2p_l33283_7da1b165d1_172
                        value_237 = _storage._copy_722c8d56560652(value_236, False)
                        _stmt_stack[-1].append(value_237)
                        value_238 = _Cell(value_237)
                        _stmt_stack[-1].append(value_238)
                        value_239 = _Cell("style")
                        _stmt_stack[-1].append(value_239)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_240 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                _stmt_stack[-1].append(value_240)
                                local_t2p_l33285_f88b058b36_240 = value_240
                                _roots.scopes[-1].append(local_t2p_l33285_f88b058b36_240)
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
                                value_242 = local_t2p_l33285_f88b058b36_240
                                value_243 = _storage._copy_722c8d56560652(value_242, False)
                                _stmt_stack[-1].append(value_243)
                                value_244 = _Cell(value_243)
                                _stmt_stack[-1].append(value_244)
                                value_245 = _Cell("width")
                                _stmt_stack[-1].append(value_245)
                                value_246 = local_t2p_l33272_26ebfb6178_47.get()
                                _stmt_stack[-1].append(value_246)
                                value_247 = _Cell(value_246)
                                _stmt_stack[-1].append(value_247)
                                value_248 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_247)
                                _stmt_stack[-1].append(value_248)
                                value_249 = _Cell(value_248)
                                _stmt_stack[-1].append(value_249)
                                value_250 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_244, value_245, value_249)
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
                                value_251 = local_t2p_l33285_f88b058b36_240
                                value_252 = _storage._copy_722c8d56560652(value_251, False)
                                _stmt_stack[-1].append(value_252)
                                value_253 = _Cell(value_252)
                                _stmt_stack[-1].append(value_253)
                                value_254 = _Cell("height")
                                _stmt_stack[-1].append(value_254)
                                value_255 = local_t2p_l33272_26ebfb6178_47.get()
                                _stmt_stack[-1].append(value_255)
                                value_256 = _Cell(value_255)
                                _stmt_stack[-1].append(value_256)
                                value_257 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_256)
                                _stmt_stack[-1].append(value_257)
                                value_258 = _Cell(value_257)
                                _stmt_stack[-1].append(value_258)
                                value_259 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_253, value_254, value_258)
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
                            value_260 = local_t2p_l33285_f88b058b36_240
                            value_261 = _storage._copy_722c8d56560652(value_260, False)
                            _stmt_stack[-1].append(value_261)
                            value_262 = value_261
                        value_263 = _Cell(value_262)
                        _stmt_stack[-1].append(value_263)
                        value_264 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_238, value_239, value_263)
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
                        value_265 = local_t2p_l33283_7da1b165d1_172
                        value_266 = _storage._copy_722c8d56560652(value_265, False)
                        _stmt_stack[-1].append(value_266)
                        value_267 = _Cell(value_266)
                        _stmt_stack[-1].append(value_267)
                        value_268 = _Cell("aria-hidden")
                        _stmt_stack[-1].append(value_268)
                        value_269 = _Cell("\"true\"")
                        _stmt_stack[-1].append(value_269)
                        value_270 = unit_8b67329c2df2.fn_t2p_rt_jsx_ts_jsJsxAttribute_6286____706e7143b5(state, value_269)
                        _stmt_stack[-1].append(value_270)
                        value_271 = _Cell(value_270)
                        _stmt_stack[-1].append(value_271)
                        value_272 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_267, value_268, value_271)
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
                        value_273 = _Vector([], 0)
                        local_t2p_l33286_3cf7984189_273 = value_273
                        _roots.scopes[-1].append(local_t2p_l33286_3cf7984189_273)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_275 = local_t2p_l33286_3cf7984189_273
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_276 = local_t2p_l33271_fb38ea36f9_43
                                value_277 = _storage._copy_722c8d56560652(value_276, False)
                                _stmt_stack[-1].append(value_277)
                                value_278 = _Cell(value_277)
                                _stmt_stack[-1].append(value_278)
                                value_279 = "step"
                                value_280 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_279,))
                                _stmt_stack[-1].append(value_280)
                                value_281 = _Cell(value_280)
                                _stmt_stack[-1].append(value_281)
                                value_282 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_278, value_281)
                                value_283 = value_282
                                value_284 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_283,))
                                _stmt_stack[-1].append(value_284)
                                local_t2p_l33287_a247f74508_284 = _roots.bind(_Cell(value_284))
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
                                while True:
                                    try:
                                        value_286 = True
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_286:
                                        break
                                    try:
                                        def value_287():
                                            with _roots.heap.statement_context:
                                                value_288 = local_t2p_l33287_a247f74508_284.get()
                                                _stmt_stack[-1].append(value_288)
                                                value_289 = _storage._copy_722c8d56560652(value_288, False)
                                                _stmt_stack[-1].append(value_289)
                                                value_290 = _Cell(value_289)
                                                _stmt_stack[-1].append(value_290)
                                                value_291 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_290)
                                                if value_291:
                                                    with _roots.heap.statement_context:
                                                        value_292 = local_t2p_l33267_2b21fcb20a_14.get()
                                                        _stmt_stack[-1].append(value_292)
                                                        value_293 = _storage._copy_722c8d56560652(value_292, False)
                                                        _stmt_stack[-1].append(value_293)
                                                        value_294 = _Cell(value_293)
                                                        _stmt_stack[-1].append(value_294)
                                                        value_295 = "done"
                                                        value_296 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_295,))
                                                        _stmt_stack[-1].append(value_296)
                                                        value_297 = _Cell(value_296)
                                                        _stmt_stack[-1].append(value_297)
                                                        value_298 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_294, value_297)
                                                        value_299 = value_298
                                                        value_300 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_299,))
                                                        _stmt_stack[-1].append(value_300)
                                                        local_t2p_l33287_a247f74508_284.value = _storage._store_722c8d56560652(local_t2p_l33287_a247f74508_284.value, value_300)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        raise _Break()
                                            with _roots.heap.statement_context:
                                                value_301 = local_t2p_l33287_a247f74508_284.get()
                                                _stmt_stack[-1].append(value_301)
                                                value_302 = _storage._copy_722c8d56560652(value_301, False)
                                                _stmt_stack[-1].append(value_302)
                                                value_303 = _Cell(value_302)
                                                _stmt_stack[-1].append(value_303)
                                                value_304 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_303)
                                                if value_304:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_305 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                                                                _stmt_stack[-1].append(value_305)
                                                                value_306 = _Cell(value_305)
                                                                _stmt_stack[-1].append(value_306)
                                                                value_307 = _Cell("__moduleExports")
                                                                _stmt_stack[-1].append(value_307)
                                                                value_308 = _Cell("__moduleExports")
                                                                _stmt_stack[-1].append(value_308)
                                                                value_309 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_306, value_307, value_308)
                                                                _stmt_stack[-1].append(value_309)
                                                                local_t2p_l33288_69648c86cd_309 = value_309
                                                                _roots.scopes[-1].append(local_t2p_l33288_69648c86cd_309)
                                                            with _roots.heap.statement_context:
                                                                value_311 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                                                                _stmt_stack[-1].append(value_311)
                                                                value_312 = _Cell(value_311)
                                                                _stmt_stack[-1].append(value_312)
                                                                value_313 = _Cell("jsx")
                                                                _stmt_stack[-1].append(value_313)
                                                                value_314 = _Cell("react/jsx-runtime")
                                                                _stmt_stack[-1].append(value_314)
                                                                value_315 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_312, value_313, value_314)
                                                                _stmt_stack[-1].append(value_315)
                                                                local_t2p_l33289_c4a5001ef1_315 = value_315
                                                                _roots.scopes[-1].append(local_t2p_l33289_c4a5001ef1_315)
                                                            with _roots.heap.statement_context:
                                                                value_317 = state.global_packages_client_ui_primitives_src_client_018722a065.get()
                                                                _stmt_stack[-1].append(value_317)
                                                                value_318 = _Cell(value_317)
                                                                _stmt_stack[-1].append(value_318)
                                                                value_319 = _Cell("IconCheckOutlineRegular")
                                                                _stmt_stack[-1].append(value_319)
                                                                value_320 = _Cell("IconCheckOutlineRegular")
                                                                _stmt_stack[-1].append(value_320)
                                                                value_321 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_318, value_319, value_320)
                                                                _stmt_stack[-1].append(value_321)
                                                                local_t2p_l33290_46b223e07d_321 = value_321
                                                                _roots.scopes[-1].append(local_t2p_l33290_46b223e07d_321)
                                                            with _roots.heap.statement_context:
                                                                value_323 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                                                _stmt_stack[-1].append(value_323)
                                                                local_t2p_l33291_839e16e090_323 = value_323
                                                                _roots.scopes[-1].append(local_t2p_l33291_839e16e090_323)
                                                            with _roots.heap.statement_context:
                                                                value_325 = local_t2p_l33291_839e16e090_323
                                                                value_326 = _storage._copy_722c8d56560652(value_325, False)
                                                                _stmt_stack[-1].append(value_326)
                                                                value_327 = _Cell(value_326)
                                                                _stmt_stack[-1].append(value_327)
                                                                value_328 = _Cell("size")
                                                                _stmt_stack[-1].append(value_328)
                                                                value_329 = local_t2p_l33272_26ebfb6178_47.get()
                                                                _stmt_stack[-1].append(value_329)
                                                                value_330 = _Cell(value_329)
                                                                _stmt_stack[-1].append(value_330)
                                                                value_331 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_330)
                                                                _stmt_stack[-1].append(value_331)
                                                                value_332 = _Cell(value_331)
                                                                _stmt_stack[-1].append(value_332)
                                                                value_333 = 2.0
                                                                value_334 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_333,))
                                                                _stmt_stack[-1].append(value_334)
                                                                value_335 = _Cell(value_334)
                                                                _stmt_stack[-1].append(value_335)
                                                                value_336 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_332, value_335)
                                                                _stmt_stack[-1].append(value_336)
                                                                value_337 = _Cell(value_336)
                                                                _stmt_stack[-1].append(value_337)
                                                                value_338 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_327, value_328, value_337)
                                                            try:
                                                                value_339 = _Vector([], 0)
                                                                local_t2p_l33292_71e1ff75c8_339 = value_339
                                                                _roots.scopes[-1].append(local_t2p_l33292_71e1ff75c8_339)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_341 = local_t2p_l33289_c4a5001ef1_315
                                                            value_342 = _storage._copy_722c8d56560652(value_341, False)
                                                            _stmt_stack[-1].append(value_342)
                                                            value_343 = _Cell(value_342)
                                                            _stmt_stack[-1].append(value_343)
                                                            value_344 = local_t2p_l33288_69648c86cd_309
                                                            value_345 = _storage._copy_722c8d56560652(value_344, False)
                                                            _stmt_stack[-1].append(value_345)
                                                            value_346 = _Cell(value_345)
                                                            _stmt_stack[-1].append(value_346)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_347 = local_t2p_l33290_46b223e07d_321
                                                                    value_348 = _storage._copy_722c8d56560652(value_347, False)
                                                                    value_349 = _Cell(value_348)
                                                                    value_350 = local_t2p_l33291_839e16e090_323
                                                                    value_351 = _storage._copy_722c8d56560652(value_350, False)
                                                                    value_352 = _Cell(value_351)
                                                                    value_353 = _Vector([value_349, value_352], 2)
                                                                    local_t2p_l33293_750e2b440f_353 = _roots.bind(_Cell(value_353))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_355 = _roots.keep(local_t2p_l33293_750e2b440f_353)
                                                                value_356 = value_355
                                                            value_357 = _Cell(value_356)
                                                            _stmt_stack[-1].append(value_357)
                                                            value_358 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_343, value_346, value_357)
                                                            _stmt_stack[-1].append(value_358)
                                                            value_359 = value_358
                                                        local_t2p_l33287_a247f74508_284.value = _storage._store_722c8d56560652(local_t2p_l33287_a247f74508_284.value, value_359)
                                                else:
                                                    with _roots.heap.statement_context:
                                                        raise _Break()
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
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
                                        value_287()
                                    except _Continue:
                                        pass
                                    except _Break:
                                        break
                                    try:
                                        pass
                                    except _Continue:
                                        continue
                                    except _Break:
                                        break
                            value_360 = local_t2p_l33287_a247f74508_284.get()
                            _stmt_stack[-1].append(value_360)
                            value_361 = _storage._copy_722c8d56560652(value_360, False)
                            _stmt_stack[-1].append(value_361)
                            value_362 = value_361
                        value_363 = value_275.capacity
                        try:
                            value_275.cells.append(_Cell(value_362))
                            value_364 = len(value_275.cells)
                            value_275.capacity = value_363 if value_364 <= value_363 else max(value_364, max(1, value_363 * 2))
                            if value_275.capacity != value_363:
                                value_275.owner = object()
                        except (MemoryError, OverflowError):
                            raise PortableFault(1, None)
                    _stmt_stack.append([])
                    try:
                        value_365 = local_t2p_l33283_7da1b165d1_172
                        value_366 = _storage._copy_722c8d56560652(value_365, False)
                        _stmt_stack[-1].append(value_366)
                        value_367 = _Cell(value_366)
                        _stmt_stack[-1].append(value_367)
                        value_368 = _Cell("children")
                        _stmt_stack[-1].append(value_368)
                        value_369 = local_t2p_l33286_3cf7984189_273
                        if 0 < 0 or 0 >= len(value_369.cells):
                            raise PortableFault(1, None)
                        value_370 = value_369.cells[0].get()
                        _stmt_stack[-1].append(value_370)
                        value_371 = _storage._copy_722c8d56560652(value_370, False)
                        _stmt_stack[-1].append(value_371)
                        value_372 = _Cell(value_371)
                        _stmt_stack[-1].append(value_372)
                        value_373 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_367, value_368, value_372)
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
                    value_374 = local_t2p_l33281_4b6c68da56_167
                    value_375 = _storage._copy_722c8d56560652(value_374, False)
                    _stmt_stack[-1].append(value_375)
                    value_376 = _Cell(value_375)
                    _stmt_stack[-1].append(value_376)
                    value_377 = local_t2p_l33280_3e680427a9_161
                    value_378 = _storage._copy_722c8d56560652(value_377, False)
                    _stmt_stack[-1].append(value_378)
                    value_379 = _Cell(value_378)
                    _stmt_stack[-1].append(value_379)
                    with _roots.heap.scope_context:
                        try:
                            value_380 = local_t2p_l33282_5543a1fbb1_170
                            value_381 = _storage._copy_722c8d56560652(value_380, False)
                            value_382 = _Cell(value_381)
                            value_383 = local_t2p_l33283_7da1b165d1_172
                            value_384 = _storage._copy_722c8d56560652(value_383, False)
                            value_385 = _Cell(value_384)
                            value_386 = _Vector([value_382, value_385], 2)
                            local_t2p_l33294_02a960d1ea_386 = _roots.bind(_Cell(value_386))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_388 = _roots.keep(local_t2p_l33294_02a960d1ea_386)
                        value_389 = value_388
                    value_390 = _Cell(value_389)
                    _stmt_stack[-1].append(value_390)
                    value_391 = unit_de618a50001c.fn_t2p_rt_core_ts_jsCall_89298____b9fe03e2df(state, value_376, value_379, value_390)
                    _stmt_stack[-1].append(value_391)
                    value_392 = value_391
                _roots.operands[0].append(value_392)
                return value_392
            try:
                value_393 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_393)
                return value_393
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_packages_client_ui_primitives_src_client_87fcafe942(state) -> None:
    "Generated function: fn_packages_client_ui_primitives_src_client_87fcafe942"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_client_7fdd60f389 = False
def fn_packages_client_ui_primitives_src_client_7fdd60f389(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_7fdd60f389"
    global _linked_fn_packages_client_ui_primitives_src_client_7fdd60f389, unit_185a29e739ab, unit_54c15ed27d95, unit_c0be01d7a087, unit_d0941e90767a, unit_e99b4e606281, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_7fdd60f389:
        from harness._translated.units.packages.client.ui_primitives.src.client import StateDot_module_8548aa95d3 as unit_185a29e739ab
        from pcc_npm_react.units import jsx_runtime_f863ed3915 as unit_54c15ed27d95
        from pcc_npm_react.units import index_10445c2f51 as unit_c0be01d7a087
        from pcc_npm_clsx.units.dist import clsx_b905da9638 as unit_d0941e90767a
        from harness._translated.units.packages.client.ui_primitives.src.client import useOngoingLoaderClock_5bb3f21488 as unit_e99b4e606281
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_7fdd60f389 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
                value_2 = _Cell(value_1)
                value_3 = state.global____npm_cache_packages_7989b441606d52b056_9c6841c317.get()
                value_4 = _Cell(value_3)
                value_5 = state.global____npm_cache_packages_40d85676dee7ae0556_51b73e8781.get()
                value_6 = _Cell(value_5)
                value_7 = state.global_t2p_css_f4920eaf8ad852afd61fa35dcaa11ca8_70c06874c2.get()
                value_8 = _Cell(value_7)
                value_9 = state.global_packages_client_ui_primitives_src_client_fe9f5eff60.get()
                value_10 = _Cell(value_9)
                value_11 = state.global_packages_client_ui_primitives_src_client_018722a065.get()
                value_12 = _Cell(value_11)
                value_13 = _Vector([value_2, value_4, value_6, value_8, value_10, value_12], 6)
                local_t2p_l33295_932f3d79b8_13 = _roots.bind(_Cell(value_13))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_15 = local_t2p_l33295_932f3d79b8_13
                _roots.operands[0].append(value_15)
                return value_15
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_client_2b7ecc97e5 = False
def fn_packages_client_ui_primitives_src_client_2b7ecc97e5(state) -> None:
    "Generated function: fn_packages_client_ui_primitives_src_client_2b7ecc97e5"
    global _linked_fn_packages_client_ui_primitives_src_client_2b7ecc97e5, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_2b7ecc97e5:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_2b7ecc97e5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_packages_client_ui_primitives_src_client_89429dc30a.get()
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
                value_4 = state.global_packages_client_ui_primitives_src_client_89429dc30a.get()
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
                value_7 = state.global_packages_client_ui_primitives_src_client_89429dc30a.get()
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

_linked_fn_packages_client_ui_primitives_src_client_9378609988 = False
def fn_packages_client_ui_primitives_src_client_9378609988(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_9378609988"
    global _linked_fn_packages_client_ui_primitives_src_client_9378609988, unit_5f1acd6a945c
    if not _linked_fn_packages_client_ui_primitives_src_client_9378609988:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_packages_client_ui_primitives_src_client_9378609988 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("StateDot")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global_packages_client_ui_primitives_src_client_89429dc30a.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("StateDot_2492")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_client_fa03673c73(state)
                    def clone():
                        return value_5()
                    return _Function(fn_packages_client_ui_primitives_src_client_fa03673c73, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_fa03673c73), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _roots.keep(_Vector([value_9], 1))
                local_t2p_l33296_c92d3c8161_10 = _roots.bind(_Cell(value_10))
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
                value_12 = local_t2p_l33296_c92d3c8161_10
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

_linked_fn_packages_client_ui_primitives_src_client_44daa890dc = False
def fn_packages_client_ui_primitives_src_client_44daa890dc(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_44daa890dc"
    global _linked_fn_packages_client_ui_primitives_src_client_44daa890dc, unit_5f1acd6a945c
    if not _linked_fn_packages_client_ui_primitives_src_client_44daa890dc:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_packages_client_ui_primitives_src_client_44daa890dc = True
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
                        return fn_packages_client_ui_primitives_src_client_75f13f6756(state)
                    def clone():
                        return value_3()
                    return _Function(fn_packages_client_ui_primitives_src_client_75f13f6756, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_75f13f6756), (state, ))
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
                        return fn_packages_client_ui_primitives_src_client_75f13f6756(state)
                    def clone():
                        return value_10()
                    return _Function(fn_packages_client_ui_primitives_src_client_75f13f6756, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_75f13f6756), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_8, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("default")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("clsx")
                _stmt_stack[-1].append(value_16)
                def value_17():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_client_5a2f4854dd(state)
                    def clone():
                        return value_17()
                    return _Function(fn_packages_client_ui_primitives_src_client_5a2f4854dd, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_5a2f4854dd), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_15, value_16, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("useRef")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("react")
                _stmt_stack[-1].append(value_23)
                def value_24():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_client_e09a177e22(state)
                    def clone():
                        return value_24()
                    return _Function(fn_packages_client_ui_primitives_src_client_e09a177e22, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_e09a177e22), (state, ))
                value_25 = _roots.keep(value_24())
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_22, value_23, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("default")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("./StateDot.module.css")
                _stmt_stack[-1].append(value_30)
                def value_31():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_client_266093357c(state)
                    def clone():
                        return value_31()
                    return _Function(fn_packages_client_ui_primitives_src_client_266093357c, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_266093357c), (state, ))
                value_32 = _roots.keep(value_31())
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_29, value_30, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("useOngoingLoaderClock")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("./useOngoingLoaderClock.ts")
                _stmt_stack[-1].append(value_37)
                def value_38():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_client_fc94e92779(state)
                    def clone():
                        return value_38()
                    return _Function(fn_packages_client_ui_primitives_src_client_fc94e92779, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_fc94e92779), (state, ))
                value_39 = _roots.keep(value_38())
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_36, value_37, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("IconCheckOutlineRegular")
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("./icons/index.tsx")
                _stmt_stack[-1].append(value_44)
                def value_45():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_client_3d3d417d00(state)
                    def clone():
                        return value_45()
                    return _Function(fn_packages_client_ui_primitives_src_client_3d3d417d00, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_3d3d417d00), (state, ))
                value_46 = _roots.keep(value_45())
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_43, value_44, value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _roots.keep(_Vector([value_7, value_14, value_21, value_28, value_35, value_42, value_49], 7))
                local_t2p_l33297_4966fc6b5a_50 = _roots.bind(_Cell(value_50))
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
                value_52 = local_t2p_l33297_4966fc6b5a_50
                _roots.operands[0].append(value_52)
                return value_52
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_client_75f13f6756 = False
def fn_packages_client_ui_primitives_src_client_75f13f6756(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_75f13f6756"
    global _linked_fn_packages_client_ui_primitives_src_client_75f13f6756, unit_54c15ed27d95
    if not _linked_fn_packages_client_ui_primitives_src_client_75f13f6756:
        from pcc_npm_react.units import jsx_runtime_f863ed3915 as unit_54c15ed27d95
        _linked_fn_packages_client_ui_primitives_src_client_75f13f6756 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_5a2f4854dd = False
def fn_packages_client_ui_primitives_src_client_5a2f4854dd(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_5a2f4854dd"
    global _linked_fn_packages_client_ui_primitives_src_client_5a2f4854dd, unit_d0941e90767a
    if not _linked_fn_packages_client_ui_primitives_src_client_5a2f4854dd:
        from pcc_npm_clsx.units.dist import clsx_b905da9638 as unit_d0941e90767a
        _linked_fn_packages_client_ui_primitives_src_client_5a2f4854dd = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_7989b441606d52b056_9c6841c317.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_e09a177e22 = False
def fn_packages_client_ui_primitives_src_client_e09a177e22(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_e09a177e22"
    global _linked_fn_packages_client_ui_primitives_src_client_e09a177e22, unit_c0be01d7a087
    if not _linked_fn_packages_client_ui_primitives_src_client_e09a177e22:
        from pcc_npm_react.units import index_10445c2f51 as unit_c0be01d7a087
        _linked_fn_packages_client_ui_primitives_src_client_e09a177e22 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_40d85676dee7ae0556_51b73e8781.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_266093357c = False
def fn_packages_client_ui_primitives_src_client_266093357c(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_266093357c"
    global _linked_fn_packages_client_ui_primitives_src_client_266093357c, unit_185a29e739ab
    if not _linked_fn_packages_client_ui_primitives_src_client_266093357c:
        from harness._translated.units.packages.client.ui_primitives.src.client import StateDot_module_8548aa95d3 as unit_185a29e739ab
        _linked_fn_packages_client_ui_primitives_src_client_266093357c = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_t2p_css_f4920eaf8ad852afd61fa35dcaa11ca8_70c06874c2.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_fc94e92779 = False
def fn_packages_client_ui_primitives_src_client_fc94e92779(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_fc94e92779"
    global _linked_fn_packages_client_ui_primitives_src_client_fc94e92779, unit_e99b4e606281
    if not _linked_fn_packages_client_ui_primitives_src_client_fc94e92779:
        from harness._translated.units.packages.client.ui_primitives.src.client import useOngoingLoaderClock_5bb3f21488 as unit_e99b4e606281
        _linked_fn_packages_client_ui_primitives_src_client_fc94e92779 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_fe9f5eff60.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_3d3d417d00 = False
def fn_packages_client_ui_primitives_src_client_3d3d417d00(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_3d3d417d00"
    global _linked_fn_packages_client_ui_primitives_src_client_3d3d417d00, unit_febf7ea6de20
    if not _linked_fn_packages_client_ui_primitives_src_client_3d3d417d00:
        from harness._translated.units.packages.client.ui_primitives.src.client.icons import index_6819f4bf6b as unit_febf7ea6de20
        _linked_fn_packages_client_ui_primitives_src_client_3d3d417d00 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_018722a065.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_4e8a271077 = False
def fn_packages_client_ui_primitives_src_client_4e8a271077(state, local_t2p_l33298_0827847909_0, local_t2p_l33299_14c90b60a5_1, local_t2p_l33300_dcbd7e1588_2, local_t2p_l33301_b14549a9cf_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_4e8a271077"
    global _linked_fn_packages_client_ui_primitives_src_client_4e8a271077, unit_51fda80c043a
    if not _linked_fn_packages_client_ui_primitives_src_client_4e8a271077:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_ui_primitives_src_client_4e8a271077 = True
    with state._heap.frame(state, (local_t2p_l33298_0827847909_0, local_t2p_l33299_14c90b60a5_1, local_t2p_l33300_dcbd7e1588_2, local_t2p_l33301_b14549a9cf_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l33299_14c90b60a5_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l33301_b14549a9cf_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l33298_0827847909_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l33301_b14549a9cf_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_packages_client_ui_primitives_src_client_68ae19768f(state, value_7, value_9, value_12, value_17)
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

_linked_fn_packages_client_ui_primitives_src_client_7d24627ba2 = False
def fn_packages_client_ui_primitives_src_client_7d24627ba2(state, local_t2p_l33302_54ce067dee_0, local_t2p_l33303_f390367f6b_1, local_t2p_l33304_e0568e6368_2, local_t2p_l33305_1609c7a753_3):
    "Generated function: fn_packages_client_ui_primitives_src_client_7d24627ba2"
    global _linked_fn_packages_client_ui_primitives_src_client_7d24627ba2, unit_51fda80c043a
    if not _linked_fn_packages_client_ui_primitives_src_client_7d24627ba2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_ui_primitives_src_client_7d24627ba2 = True
    with state._heap.frame(state, (local_t2p_l33302_54ce067dee_0, local_t2p_l33303_f390367f6b_1, local_t2p_l33304_e0568e6368_2, local_t2p_l33305_1609c7a753_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l33303_f390367f6b_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l33305_1609c7a753_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l33302_54ce067dee_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l33305_1609c7a753_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_packages_client_ui_primitives_src_client_3ffe353bf1(state, value_7, value_9, value_12, value_17)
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

def fn_packages_client_ui_primitives_src_client_9cf3eb84aa(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_9cf3eb84aa"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_client_89429dc30a.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_client_fa03673c73 = False
def fn_packages_client_ui_primitives_src_client_fa03673c73(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_fa03673c73"
    global _linked_fn_packages_client_ui_primitives_src_client_fa03673c73, unit_73e301235121
    if not _linked_fn_packages_client_ui_primitives_src_client_fa03673c73:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_packages_client_ui_primitives_src_client_fa03673c73 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("packages_client_ui_primitives_src_client_StateDot_tsx:2492")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("StateDot")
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
                        return fn_packages_client_ui_primitives_src_client_7d24627ba2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_packages_client_ui_primitives_src_client_7d24627ba2, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_7d24627ba2), (state, ))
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

_linked_fn_packages_client_ui_primitives_src_client_631c2c5b12 = False
def fn_packages_client_ui_primitives_src_client_631c2c5b12(state) -> None:
    "Generated function: fn_packages_client_ui_primitives_src_client_631c2c5b12"
    global _linked_fn_packages_client_ui_primitives_src_client_631c2c5b12, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_631c2c5b12:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_631c2c5b12 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_packages_client_ui_primitives_src_client_89429dc30a.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_client_7fdd60f389(state)
                    def clone():
                        return value_3()
                    return _Function(fn_packages_client_ui_primitives_src_client_7fdd60f389, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_7fdd60f389), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_client_87fcafe942(state)
                    def clone():
                        return value_6()
                    return _Function(fn_packages_client_ui_primitives_src_client_87fcafe942, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_87fcafe942), (state, ))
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
                value_10 = state.global_packages_client_ui_primitives_src_client_89429dc30a.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_client_9378609988(state)
                    def clone():
                        return value_12()
                    return _Function(fn_packages_client_ui_primitives_src_client_9378609988, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_9378609988), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn_packages_client_ui_primitives_src_client_44daa890dc(state)
                    def clone():
                        return value_15()
                    return _Function(fn_packages_client_ui_primitives_src_client_44daa890dc, invoke, clone, state._function_code(fn_packages_client_ui_primitives_src_client_44daa890dc), (state, ))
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

_linked_fn_packages_client_ui_primitives_src_client_1c31de3989 = False
def fn_packages_client_ui_primitives_src_client_1c31de3989(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_1c31de3989"
    global _linked_fn_packages_client_ui_primitives_src_client_1c31de3989, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_client_1c31de3989:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_client_1c31de3989 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l72908_2782c321a3_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l72908_2782c321a3_1)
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

def fn_packages_client_ui_primitives_src_client_8f447bdf81(state) -> None:
    "Generated function: fn_packages_client_ui_primitives_src_client_8f447bdf81"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_packages_client_ui_primitives_src_client_631c2c5b12(state)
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

def fn_packages_client_ui_primitives_src_client_7ba672118c(state):
    "Generated function: fn_packages_client_ui_primitives_src_client_7ba672118c"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_packages_client_ui_primitives_src_client_1c31de3989(state)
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

def fn_packages_client_ui_primitives_src_client_8832d51e4e(state) -> None:
    "Generated function: fn_packages_client_ui_primitives_src_client_8832d51e4e"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_packages_client_ui_primitives_src_client_8f447bdf81(state)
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
