# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_react._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_react import _values as _storage
_linked_fn____npm_cache_packages_40d85676dee7ae0556_4cb6bbf96d = False
def fn____npm_cache_packages_40d85676dee7ae0556_4cb6bbf96d(state, local_t2p_l68954_06b0fe6e8e_0) -> None:
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_4cb6bbf96d"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_4cb6bbf96d, unit_090780a643c1, unit_1034c6c2af5e, unit_11d356512a4f, unit_17b7e9211340, unit_1896989b8128, unit_1dc316610b36, unit_1f9095525dce, unit_232313f05355, unit_3a0f796b655e, unit_4d89f1d7a209, unit_4f305b13f833, unit_51fda80c043a, unit_737c6804da56, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b09022755016, unit_b2da44606f2a, unit_c5fed1039dd5, unit_cb6774967185, unit_cd40dbf1a1a1, unit_d79bc5f7d0bd, unit_e2652c611e83, unit_e6652cdee45c, unit_fa6768f26563, unit_fcb90359f6bd
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_4cb6bbf96d:
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_3 as unit_090780a643c1
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_8 as unit_1034c6c2af5e
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_b as unit_11d356512a4f
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_7 as unit_17b7e9211340
        from pcc_node_runtime.runtime.units.runtime_source.commonjs_843e2d6de5.functions import part_7 as unit_1896989b8128
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_c as unit_1dc316610b36
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_d as unit_1f9095525dce
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_1 as unit_3a0f796b655e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_a as unit_4f305b13f833
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_5 as unit_737c6804da56
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_e as unit_b09022755016
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_f as unit_b2da44606f2a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_0 as unit_cb6774967185
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_6 as unit_cd40dbf1a1a1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_9 as unit_e2652c611e83
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_2 as unit_fcb90359f6bd
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_4cb6bbf96d = True
    with state._heap.frame(state, (local_t2p_l68954_06b0fe6e8e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l68954_06b0fe6e8e_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("exports")
                _stmt_stack[-1].append(value_4)
                value_5 = unit_1896989b8128.fn_t2p_rt_commonjs_ts_jsCommonJsParameter_1_50a50dddc5(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l68955_a9aee73922_5 = value_5
                _roots.scopes[-1].append(local_t2p_l68955_a9aee73922_5)
            except (_Return, _Thrown) as _stmt_error:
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
                value_7 = local_t2p_l68954_06b0fe6e8e_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("require")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_1896989b8128.fn_t2p_rt_commonjs_ts_jsCommonJsParameter_1_50a50dddc5(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l68956_25f6f10140_10 = value_10
                _roots.scopes[-1].append(local_t2p_l68956_25f6f10140_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l68954_06b0fe6e8e_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("module")
                _stmt_stack[-1].append(value_14)
                value_15 = unit_1896989b8128.fn_t2p_rt_commonjs_ts_jsCommonJsParameter_1_50a50dddc5(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l68957_ecf4f17331_15 = value_15
                _roots.scopes[-1].append(local_t2p_l68957_ecf4f17331_15)
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = _Cell("getIteratorFn")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l68958_eaac587f7c_19 = value_19
                _roots.scopes[-1].append(local_t2p_l68958_eaac587f7c_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l68958_eaac587f7c_19
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_24)
            except (_Return, _Thrown) as _stmt_error:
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
                value_26 = _Cell("Component")
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(True)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                local_t2p_l68959_983bbcb446_28 = value_28
                _roots.scopes[-1].append(local_t2p_l68959_983bbcb446_28)
            except (_Return, _Thrown) as _stmt_error:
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
                value_30 = local_t2p_l68959_983bbcb446_28
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_31, value_33)
            except (_Return, _Thrown) as _stmt_error:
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
                value_35 = _Cell("ComponentDummy")
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(True)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_35, value_36)
                _stmt_stack[-1].append(value_37)
                local_t2p_l68960_5e8c41edcc_37 = value_37
                _roots.scopes[-1].append(local_t2p_l68960_5e8c41edcc_37)
            except (_Return, _Thrown) as _stmt_error:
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
                value_39 = local_t2p_l68960_5e8c41edcc_37
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_40, value_42)
            except (_Return, _Thrown) as _stmt_error:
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
                value_44 = _Cell("PureComponent")
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(True)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_44, value_45)
                _stmt_stack[-1].append(value_46)
                local_t2p_l68961_682fe7b49c_46 = value_46
                _roots.scopes[-1].append(local_t2p_l68961_682fe7b49c_46)
            except (_Return, _Thrown) as _stmt_error:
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
                value_48 = local_t2p_l68961_682fe7b49c_46
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_49, value_51)
            except (_Return, _Thrown) as _stmt_error:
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
                value_53 = _Cell("noop")
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(True)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_53, value_54)
                _stmt_stack[-1].append(value_55)
                local_t2p_l68962_9f08ecb8b5_55 = value_55
                _roots.scopes[-1].append(local_t2p_l68962_9f08ecb8b5_55)
            except (_Return, _Thrown) as _stmt_error:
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
                value_57 = local_t2p_l68962_9f08ecb8b5_55
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_58, value_60)
            except (_Return, _Thrown) as _stmt_error:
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
                value_62 = _Cell("ReactElement")
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(True)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_62, value_63)
                _stmt_stack[-1].append(value_64)
                local_t2p_l68963_ce17495d63_64 = value_64
                _roots.scopes[-1].append(local_t2p_l68963_ce17495d63_64)
            except (_Return, _Thrown) as _stmt_error:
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
                value_66 = local_t2p_l68963_ce17495d63_64
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_67, value_69)
            except (_Return, _Thrown) as _stmt_error:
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
                value_71 = _Cell("cloneAndReplaceKey")
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(True)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_71, value_72)
                _stmt_stack[-1].append(value_73)
                local_t2p_l68964_8bf44861e2_73 = value_73
                _roots.scopes[-1].append(local_t2p_l68964_8bf44861e2_73)
            except (_Return, _Thrown) as _stmt_error:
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
                value_75 = local_t2p_l68964_8bf44861e2_73
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_76, value_78)
            except (_Return, _Thrown) as _stmt_error:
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
                value_80 = _Cell("isValidElement")
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(True)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_80, value_81)
                _stmt_stack[-1].append(value_82)
                local_t2p_l68965_88f46ca4c1_82 = value_82
                _roots.scopes[-1].append(local_t2p_l68965_88f46ca4c1_82)
            except (_Return, _Thrown) as _stmt_error:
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
                value_84 = local_t2p_l68965_88f46ca4c1_82
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_85, value_87)
            except (_Return, _Thrown) as _stmt_error:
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
                value_89 = _Cell("escape")
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(True)
                _stmt_stack[-1].append(value_90)
                value_91 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_89, value_90)
                _stmt_stack[-1].append(value_91)
                local_t2p_l68966_a1a007273b_91 = value_91
                _roots.scopes[-1].append(local_t2p_l68966_a1a007273b_91)
            except (_Return, _Thrown) as _stmt_error:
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
                value_93 = local_t2p_l68966_a1a007273b_91
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_94, value_96)
            except (_Return, _Thrown) as _stmt_error:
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
                value_98 = _Cell("getElementKey")
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(True)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_98, value_99)
                _stmt_stack[-1].append(value_100)
                local_t2p_l68967_eb73bcc6ab_100 = value_100
                _roots.scopes[-1].append(local_t2p_l68967_eb73bcc6ab_100)
            except (_Return, _Thrown) as _stmt_error:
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
                value_102 = local_t2p_l68967_eb73bcc6ab_100
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_103, value_105)
            except (_Return, _Thrown) as _stmt_error:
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
                value_107 = _Cell("resolveThenable")
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(True)
                _stmt_stack[-1].append(value_108)
                value_109 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_107, value_108)
                _stmt_stack[-1].append(value_109)
                local_t2p_l68968_442fee9d49_109 = value_109
                _roots.scopes[-1].append(local_t2p_l68968_442fee9d49_109)
            except (_Return, _Thrown) as _stmt_error:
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
                value_111 = local_t2p_l68968_442fee9d49_109
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_112, value_114)
            except (_Return, _Thrown) as _stmt_error:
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
                value_116 = _Cell("mapIntoArray")
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(True)
                _stmt_stack[-1].append(value_117)
                value_118 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_116, value_117)
                _stmt_stack[-1].append(value_118)
                local_t2p_l68969_2b1780e0d1_118 = value_118
                _roots.scopes[-1].append(local_t2p_l68969_2b1780e0d1_118)
            except (_Return, _Thrown) as _stmt_error:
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
                value_120 = local_t2p_l68969_2b1780e0d1_118
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_121, value_123)
            except (_Return, _Thrown) as _stmt_error:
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
                value_125 = _Cell("mapChildren")
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(True)
                _stmt_stack[-1].append(value_126)
                value_127 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_125, value_126)
                _stmt_stack[-1].append(value_127)
                local_t2p_l68970_e1787bbe3d_127 = value_127
                _roots.scopes[-1].append(local_t2p_l68970_e1787bbe3d_127)
            except (_Return, _Thrown) as _stmt_error:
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
                value_129 = local_t2p_l68970_e1787bbe3d_127
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_130, value_132)
            except (_Return, _Thrown) as _stmt_error:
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
                value_134 = _Cell("lazyInitializer")
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(True)
                _stmt_stack[-1].append(value_135)
                value_136 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_134, value_135)
                _stmt_stack[-1].append(value_136)
                local_t2p_l68971_326a66f9a6_136 = value_136
                _roots.scopes[-1].append(local_t2p_l68971_326a66f9a6_136)
            except (_Return, _Thrown) as _stmt_error:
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
                value_138 = local_t2p_l68971_326a66f9a6_136
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_139, value_141)
            except (_Return, _Thrown) as _stmt_error:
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
                value_143 = _Cell("startTransition")
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell(True)
                _stmt_stack[-1].append(value_144)
                value_145 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_143, value_144)
                _stmt_stack[-1].append(value_145)
                local_t2p_l68972_7a4ce6e35e_145 = value_145
                _roots.scopes[-1].append(local_t2p_l68972_7a4ce6e35e_145)
            except (_Return, _Thrown) as _stmt_error:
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
                value_147 = local_t2p_l68972_7a4ce6e35e_145
                value_148 = _Cell(value_147)
                _stmt_stack[-1].append(value_148)
                value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_149)
                value_150 = _Cell(value_149)
                _stmt_stack[-1].append(value_150)
                value_151 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_148, value_150)
            except (_Return, _Thrown) as _stmt_error:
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
                value_152 = _Cell("addTransitionType")
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell(True)
                _stmt_stack[-1].append(value_153)
                value_154 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_152, value_153)
                _stmt_stack[-1].append(value_154)
                local_t2p_l68973_393c008c31_154 = value_154
                _roots.scopes[-1].append(local_t2p_l68973_393c008c31_154)
            except (_Return, _Thrown) as _stmt_error:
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
                value_156 = local_t2p_l68973_393c008c31_154
                value_157 = _Cell(value_156)
                _stmt_stack[-1].append(value_157)
                value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell(value_158)
                _stmt_stack[-1].append(value_159)
                value_160 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_157, value_159)
            except (_Return, _Thrown) as _stmt_error:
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
                value_161 = _Cell("REACT_ELEMENT_TYPE")
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell(True)
                _stmt_stack[-1].append(value_162)
                value_163 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_161, value_162)
                _stmt_stack[-1].append(value_163)
                local_t2p_l68974_7395e464ff_163 = value_163
                _roots.scopes[-1].append(local_t2p_l68974_7395e464ff_163)
            except (_Return, _Thrown) as _stmt_error:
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
                value_165 = local_t2p_l68974_7395e464ff_163
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell(value_167)
                _stmt_stack[-1].append(value_168)
                value_169 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_166, value_168)
            except (_Return, _Thrown) as _stmt_error:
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
                value_170 = _Cell("REACT_PORTAL_TYPE")
                _stmt_stack[-1].append(value_170)
                value_171 = _Cell(True)
                _stmt_stack[-1].append(value_171)
                value_172 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_170, value_171)
                _stmt_stack[-1].append(value_172)
                local_t2p_l68975_cb81a91415_172 = value_172
                _roots.scopes[-1].append(local_t2p_l68975_cb81a91415_172)
            except (_Return, _Thrown) as _stmt_error:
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
                value_174 = local_t2p_l68975_cb81a91415_172
                value_175 = _Cell(value_174)
                _stmt_stack[-1].append(value_175)
                value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_176)
                value_177 = _Cell(value_176)
                _stmt_stack[-1].append(value_177)
                value_178 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_175, value_177)
            except (_Return, _Thrown) as _stmt_error:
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
                value_179 = _Cell("REACT_FRAGMENT_TYPE")
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell(True)
                _stmt_stack[-1].append(value_180)
                value_181 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_179, value_180)
                _stmt_stack[-1].append(value_181)
                local_t2p_l68976_cbcdb89fb2_181 = value_181
                _roots.scopes[-1].append(local_t2p_l68976_cbcdb89fb2_181)
            except (_Return, _Thrown) as _stmt_error:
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
                value_183 = local_t2p_l68976_cbcdb89fb2_181
                value_184 = _Cell(value_183)
                _stmt_stack[-1].append(value_184)
                value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_185)
                value_186 = _Cell(value_185)
                _stmt_stack[-1].append(value_186)
                value_187 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_184, value_186)
            except (_Return, _Thrown) as _stmt_error:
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
                value_188 = _Cell("REACT_STRICT_MODE_TYPE")
                _stmt_stack[-1].append(value_188)
                value_189 = _Cell(True)
                _stmt_stack[-1].append(value_189)
                value_190 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_188, value_189)
                _stmt_stack[-1].append(value_190)
                local_t2p_l68977_fddb78b366_190 = value_190
                _roots.scopes[-1].append(local_t2p_l68977_fddb78b366_190)
            except (_Return, _Thrown) as _stmt_error:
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
                value_192 = local_t2p_l68977_fddb78b366_190
                value_193 = _Cell(value_192)
                _stmt_stack[-1].append(value_193)
                value_194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_193, value_195)
            except (_Return, _Thrown) as _stmt_error:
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
                value_197 = _Cell("REACT_PROFILER_TYPE")
                _stmt_stack[-1].append(value_197)
                value_198 = _Cell(True)
                _stmt_stack[-1].append(value_198)
                value_199 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_197, value_198)
                _stmt_stack[-1].append(value_199)
                local_t2p_l68978_c3235f33f5_199 = value_199
                _roots.scopes[-1].append(local_t2p_l68978_c3235f33f5_199)
            except (_Return, _Thrown) as _stmt_error:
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
                value_201 = local_t2p_l68978_c3235f33f5_199
                value_202 = _Cell(value_201)
                _stmt_stack[-1].append(value_202)
                value_203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_203)
                value_204 = _Cell(value_203)
                _stmt_stack[-1].append(value_204)
                value_205 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_202, value_204)
            except (_Return, _Thrown) as _stmt_error:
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
                value_206 = _Cell("REACT_CONSUMER_TYPE")
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell(True)
                _stmt_stack[-1].append(value_207)
                value_208 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_206, value_207)
                _stmt_stack[-1].append(value_208)
                local_t2p_l68979_885d41ca1e_208 = value_208
                _roots.scopes[-1].append(local_t2p_l68979_885d41ca1e_208)
            except (_Return, _Thrown) as _stmt_error:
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
                value_210 = local_t2p_l68979_885d41ca1e_208
                value_211 = _Cell(value_210)
                _stmt_stack[-1].append(value_211)
                value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_212)
                value_213 = _Cell(value_212)
                _stmt_stack[-1].append(value_213)
                value_214 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_211, value_213)
            except (_Return, _Thrown) as _stmt_error:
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
                value_215 = _Cell("REACT_CONTEXT_TYPE")
                _stmt_stack[-1].append(value_215)
                value_216 = _Cell(True)
                _stmt_stack[-1].append(value_216)
                value_217 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_215, value_216)
                _stmt_stack[-1].append(value_217)
                local_t2p_l68980_c3135237db_217 = value_217
                _roots.scopes[-1].append(local_t2p_l68980_c3135237db_217)
            except (_Return, _Thrown) as _stmt_error:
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
                value_219 = local_t2p_l68980_c3135237db_217
                value_220 = _Cell(value_219)
                _stmt_stack[-1].append(value_220)
                value_221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_221)
                value_222 = _Cell(value_221)
                _stmt_stack[-1].append(value_222)
                value_223 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_220, value_222)
            except (_Return, _Thrown) as _stmt_error:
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
                value_224 = _Cell("REACT_FORWARD_REF_TYPE")
                _stmt_stack[-1].append(value_224)
                value_225 = _Cell(True)
                _stmt_stack[-1].append(value_225)
                value_226 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_224, value_225)
                _stmt_stack[-1].append(value_226)
                local_t2p_l68981_4bb773bf63_226 = value_226
                _roots.scopes[-1].append(local_t2p_l68981_4bb773bf63_226)
            except (_Return, _Thrown) as _stmt_error:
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
                value_228 = local_t2p_l68981_4bb773bf63_226
                value_229 = _Cell(value_228)
                _stmt_stack[-1].append(value_229)
                value_230 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_230)
                value_231 = _Cell(value_230)
                _stmt_stack[-1].append(value_231)
                value_232 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_229, value_231)
            except (_Return, _Thrown) as _stmt_error:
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
                value_233 = _Cell("REACT_SUSPENSE_TYPE")
                _stmt_stack[-1].append(value_233)
                value_234 = _Cell(True)
                _stmt_stack[-1].append(value_234)
                value_235 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_233, value_234)
                _stmt_stack[-1].append(value_235)
                local_t2p_l68982_254e0015f7_235 = value_235
                _roots.scopes[-1].append(local_t2p_l68982_254e0015f7_235)
            except (_Return, _Thrown) as _stmt_error:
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
                value_237 = local_t2p_l68982_254e0015f7_235
                value_238 = _Cell(value_237)
                _stmt_stack[-1].append(value_238)
                value_239 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_239)
                value_240 = _Cell(value_239)
                _stmt_stack[-1].append(value_240)
                value_241 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_238, value_240)
            except (_Return, _Thrown) as _stmt_error:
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
                value_242 = _Cell("REACT_MEMO_TYPE")
                _stmt_stack[-1].append(value_242)
                value_243 = _Cell(True)
                _stmt_stack[-1].append(value_243)
                value_244 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_242, value_243)
                _stmt_stack[-1].append(value_244)
                local_t2p_l68983_c9a803ec48_244 = value_244
                _roots.scopes[-1].append(local_t2p_l68983_c9a803ec48_244)
            except (_Return, _Thrown) as _stmt_error:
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
                value_246 = local_t2p_l68983_c9a803ec48_244
                value_247 = _Cell(value_246)
                _stmt_stack[-1].append(value_247)
                value_248 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_248)
                value_249 = _Cell(value_248)
                _stmt_stack[-1].append(value_249)
                value_250 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_247, value_249)
            except (_Return, _Thrown) as _stmt_error:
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
                value_251 = _Cell("REACT_LAZY_TYPE")
                _stmt_stack[-1].append(value_251)
                value_252 = _Cell(True)
                _stmt_stack[-1].append(value_252)
                value_253 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_251, value_252)
                _stmt_stack[-1].append(value_253)
                local_t2p_l68984_e026473286_253 = value_253
                _roots.scopes[-1].append(local_t2p_l68984_e026473286_253)
            except (_Return, _Thrown) as _stmt_error:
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
                value_255 = local_t2p_l68984_e026473286_253
                value_256 = _Cell(value_255)
                _stmt_stack[-1].append(value_256)
                value_257 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_257)
                value_258 = _Cell(value_257)
                _stmt_stack[-1].append(value_258)
                value_259 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_256, value_258)
            except (_Return, _Thrown) as _stmt_error:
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
                value_260 = _Cell("REACT_ACTIVITY_TYPE")
                _stmt_stack[-1].append(value_260)
                value_261 = _Cell(True)
                _stmt_stack[-1].append(value_261)
                value_262 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_260, value_261)
                _stmt_stack[-1].append(value_262)
                local_t2p_l68985_2056bd34a1_262 = value_262
                _roots.scopes[-1].append(local_t2p_l68985_2056bd34a1_262)
            except (_Return, _Thrown) as _stmt_error:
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
                value_264 = local_t2p_l68985_2056bd34a1_262
                value_265 = _Cell(value_264)
                _stmt_stack[-1].append(value_265)
                value_266 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_266)
                value_267 = _Cell(value_266)
                _stmt_stack[-1].append(value_267)
                value_268 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_265, value_267)
            except (_Return, _Thrown) as _stmt_error:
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
                value_269 = _Cell("REACT_VIEW_TRANSITION_TYPE")
                _stmt_stack[-1].append(value_269)
                value_270 = _Cell(True)
                _stmt_stack[-1].append(value_270)
                value_271 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_269, value_270)
                _stmt_stack[-1].append(value_271)
                local_t2p_l68986_f2ec914ba4_271 = value_271
                _roots.scopes[-1].append(local_t2p_l68986_f2ec914ba4_271)
            except (_Return, _Thrown) as _stmt_error:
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
                value_273 = local_t2p_l68986_f2ec914ba4_271
                value_274 = _Cell(value_273)
                _stmt_stack[-1].append(value_274)
                value_275 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_275)
                value_276 = _Cell(value_275)
                _stmt_stack[-1].append(value_276)
                value_277 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_274, value_276)
            except (_Return, _Thrown) as _stmt_error:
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
                value_278 = _Cell("MAYBE_ITERATOR_SYMBOL")
                _stmt_stack[-1].append(value_278)
                value_279 = _Cell(True)
                _stmt_stack[-1].append(value_279)
                value_280 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_278, value_279)
                _stmt_stack[-1].append(value_280)
                local_t2p_l68987_4712fad0cc_280 = value_280
                _roots.scopes[-1].append(local_t2p_l68987_4712fad0cc_280)
            except (_Return, _Thrown) as _stmt_error:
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
                value_282 = local_t2p_l68987_4712fad0cc_280
                value_283 = _Cell(value_282)
                _stmt_stack[-1].append(value_283)
                value_284 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_284)
                value_285 = _Cell(value_284)
                _stmt_stack[-1].append(value_285)
                value_286 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_283, value_285)
            except (_Return, _Thrown) as _stmt_error:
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
                value_287 = _Cell("ReactNoopUpdateQueue")
                _stmt_stack[-1].append(value_287)
                value_288 = _Cell(True)
                _stmt_stack[-1].append(value_288)
                value_289 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_287, value_288)
                _stmt_stack[-1].append(value_289)
                local_t2p_l68988_3a617419cb_289 = value_289
                _roots.scopes[-1].append(local_t2p_l68988_3a617419cb_289)
            except (_Return, _Thrown) as _stmt_error:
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
                value_291 = local_t2p_l68988_3a617419cb_289
                value_292 = _Cell(value_291)
                _stmt_stack[-1].append(value_292)
                value_293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_293)
                value_294 = _Cell(value_293)
                _stmt_stack[-1].append(value_294)
                value_295 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_292, value_294)
            except (_Return, _Thrown) as _stmt_error:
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
                value_296 = _Cell("assign")
                _stmt_stack[-1].append(value_296)
                value_297 = _Cell(True)
                _stmt_stack[-1].append(value_297)
                value_298 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_296, value_297)
                _stmt_stack[-1].append(value_298)
                local_t2p_l68989_d663adc8cb_298 = value_298
                _roots.scopes[-1].append(local_t2p_l68989_d663adc8cb_298)
            except (_Return, _Thrown) as _stmt_error:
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
                value_300 = local_t2p_l68989_d663adc8cb_298
                value_301 = _Cell(value_300)
                _stmt_stack[-1].append(value_301)
                value_302 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_302)
                value_303 = _Cell(value_302)
                _stmt_stack[-1].append(value_303)
                value_304 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_301, value_303)
            except (_Return, _Thrown) as _stmt_error:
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
                value_305 = _Cell("emptyObject")
                _stmt_stack[-1].append(value_305)
                value_306 = _Cell(True)
                _stmt_stack[-1].append(value_306)
                value_307 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_305, value_306)
                _stmt_stack[-1].append(value_307)
                local_t2p_l68990_7303952773_307 = value_307
                _roots.scopes[-1].append(local_t2p_l68990_7303952773_307)
            except (_Return, _Thrown) as _stmt_error:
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
                value_309 = local_t2p_l68990_7303952773_307
                value_310 = _Cell(value_309)
                _stmt_stack[-1].append(value_310)
                value_311 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_311)
                value_312 = _Cell(value_311)
                _stmt_stack[-1].append(value_312)
                value_313 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_310, value_312)
            except (_Return, _Thrown) as _stmt_error:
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
                value_314 = _Cell("pureComponentPrototype")
                _stmt_stack[-1].append(value_314)
                value_315 = _Cell(True)
                _stmt_stack[-1].append(value_315)
                value_316 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_314, value_315)
                _stmt_stack[-1].append(value_316)
                local_t2p_l68991_1f1839f2c1_316 = value_316
                _roots.scopes[-1].append(local_t2p_l68991_1f1839f2c1_316)
            except (_Return, _Thrown) as _stmt_error:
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
                value_318 = local_t2p_l68991_1f1839f2c1_316
                value_319 = _Cell(value_318)
                _stmt_stack[-1].append(value_319)
                value_320 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_320)
                value_321 = _Cell(value_320)
                _stmt_stack[-1].append(value_321)
                value_322 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_319, value_321)
            except (_Return, _Thrown) as _stmt_error:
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
                value_323 = _Cell("isArrayImpl")
                _stmt_stack[-1].append(value_323)
                value_324 = _Cell(True)
                _stmt_stack[-1].append(value_324)
                value_325 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_323, value_324)
                _stmt_stack[-1].append(value_325)
                local_t2p_l68992_165449494c_325 = value_325
                _roots.scopes[-1].append(local_t2p_l68992_165449494c_325)
            except (_Return, _Thrown) as _stmt_error:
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
                value_327 = local_t2p_l68992_165449494c_325
                value_328 = _Cell(value_327)
                _stmt_stack[-1].append(value_328)
                value_329 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_329)
                value_330 = _Cell(value_329)
                _stmt_stack[-1].append(value_330)
                value_331 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_328, value_330)
            except (_Return, _Thrown) as _stmt_error:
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
                value_332 = _Cell("ReactSharedInternals")
                _stmt_stack[-1].append(value_332)
                value_333 = _Cell(True)
                _stmt_stack[-1].append(value_333)
                value_334 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_332, value_333)
                _stmt_stack[-1].append(value_334)
                local_t2p_l68993_7091bc5e89_334 = value_334
                _roots.scopes[-1].append(local_t2p_l68993_7091bc5e89_334)
            except (_Return, _Thrown) as _stmt_error:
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
                value_336 = local_t2p_l68993_7091bc5e89_334
                value_337 = _Cell(value_336)
                _stmt_stack[-1].append(value_337)
                value_338 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_338)
                value_339 = _Cell(value_338)
                _stmt_stack[-1].append(value_339)
                value_340 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_337, value_339)
            except (_Return, _Thrown) as _stmt_error:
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
                value_341 = _Cell("hasOwnProperty")
                _stmt_stack[-1].append(value_341)
                value_342 = _Cell(True)
                _stmt_stack[-1].append(value_342)
                value_343 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_341, value_342)
                _stmt_stack[-1].append(value_343)
                local_t2p_l68994_6f50551048_343 = value_343
                _roots.scopes[-1].append(local_t2p_l68994_6f50551048_343)
            except (_Return, _Thrown) as _stmt_error:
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
                value_345 = local_t2p_l68994_6f50551048_343
                value_346 = _Cell(value_345)
                _stmt_stack[-1].append(value_346)
                value_347 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_347)
                value_348 = _Cell(value_347)
                _stmt_stack[-1].append(value_348)
                value_349 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_346, value_348)
            except (_Return, _Thrown) as _stmt_error:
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
                value_350 = _Cell("userProvidedKeyEscapeRegex")
                _stmt_stack[-1].append(value_350)
                value_351 = _Cell(True)
                _stmt_stack[-1].append(value_351)
                value_352 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_350, value_351)
                _stmt_stack[-1].append(value_352)
                local_t2p_l68995_68a653db93_352 = value_352
                _roots.scopes[-1].append(local_t2p_l68995_68a653db93_352)
            except (_Return, _Thrown) as _stmt_error:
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
                value_354 = local_t2p_l68995_68a653db93_352
                value_355 = _Cell(value_354)
                _stmt_stack[-1].append(value_355)
                value_356 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_356)
                value_357 = _Cell(value_356)
                _stmt_stack[-1].append(value_357)
                value_358 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_355, value_357)
            except (_Return, _Thrown) as _stmt_error:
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
                value_359 = _Cell("reportGlobalError")
                _stmt_stack[-1].append(value_359)
                value_360 = _Cell(True)
                _stmt_stack[-1].append(value_360)
                value_361 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_359, value_360)
                _stmt_stack[-1].append(value_361)
                local_t2p_l68996_b36e8fed27_361 = value_361
                _roots.scopes[-1].append(local_t2p_l68996_b36e8fed27_361)
            except (_Return, _Thrown) as _stmt_error:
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
                value_363 = local_t2p_l68996_b36e8fed27_361
                value_364 = _Cell(value_363)
                _stmt_stack[-1].append(value_364)
                value_365 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_365)
                value_366 = _Cell(value_365)
                _stmt_stack[-1].append(value_366)
                value_367 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_364, value_366)
            except (_Return, _Thrown) as _stmt_error:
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
                value_368 = _Cell("Children")
                _stmt_stack[-1].append(value_368)
                value_369 = _Cell(True)
                _stmt_stack[-1].append(value_369)
                value_370 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_368, value_369)
                _stmt_stack[-1].append(value_370)
                local_t2p_l68997_bec3ca9dad_370 = value_370
                _roots.scopes[-1].append(local_t2p_l68997_bec3ca9dad_370)
            except (_Return, _Thrown) as _stmt_error:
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
                value_372 = local_t2p_l68997_bec3ca9dad_370
                value_373 = _Cell(value_372)
                _stmt_stack[-1].append(value_373)
                value_374 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_374)
                value_375 = _Cell(value_374)
                _stmt_stack[-1].append(value_375)
                value_376 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_373, value_375)
            except (_Return, _Thrown) as _stmt_error:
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
                value_377 = local_t2p_l68954_06b0fe6e8e_0.get()
                _stmt_stack[-1].append(value_377)
                value_378 = _Cell(value_377)
                _stmt_stack[-1].append(value_378)
                value_379 = unit_1896989b8128.fn_t2p_rt_commonjs_ts_jsCommonJsReceiver_11_2f126911b8(state, value_378)
                _stmt_stack[-1].append(value_379)
                local_t2p_l68998_5918976a57_379 = value_379
                _roots.scopes[-1].append(local_t2p_l68998_5918976a57_379)
            except (_Return, _Thrown) as _stmt_error:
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
                value_381 = local_t2p_l68958_eaac587f7c_19
                value_382 = _Cell(value_381)
                _stmt_stack[-1].append(value_382)
                value_383 = _Cell("getIteratorFn")
                _stmt_stack[-1].append(value_383)
                value_384 = _Cell(1.0)
                _stmt_stack[-1].append(value_384)
                value_385 = _Cell("")
                _stmt_stack[-1].append(value_385)
                value_386 = _Cell(True)
                _stmt_stack[-1].append(value_386)
                value_387 = _Cell(True)
                _stmt_stack[-1].append(value_387)
                value_388 = local_t2p_l68987_4712fad0cc_280
                value_389 = _Cell(value_388)
                _stmt_stack[-1].append(value_389)
                def value_390(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_737c6804da56.fn____npm_cache_packages_40d85676dee7ae0556_ebe8e19cf5(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_391 = capture0.get()
                        value_392 = _Cell(value_391)
                        return value_390(value_392)
                    return _Function(unit_737c6804da56.fn____npm_cache_packages_40d85676dee7ae0556_ebe8e19cf5, invoke, clone, state._function_code(unit_737c6804da56.fn____npm_cache_packages_40d85676dee7ae0556_ebe8e19cf5), (state, capture0,))
                value_393 = _roots.keep(value_390(value_389))
                value_394 = _Cell(value_393)
                _stmt_stack[-1].append(value_394)
                value_395 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_383, value_384, value_385, value_386, value_387, value_394)
                _stmt_stack[-1].append(value_395)
                value_396 = _Cell(value_395)
                _stmt_stack[-1].append(value_396)
                value_397 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_382, value_396)
            except (_Return, _Thrown) as _stmt_error:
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
                value_398 = local_t2p_l68959_983bbcb446_28
                value_399 = _Cell(value_398)
                _stmt_stack[-1].append(value_399)
                value_400 = _Cell("Component")
                _stmt_stack[-1].append(value_400)
                value_401 = _Cell(3.0)
                _stmt_stack[-1].append(value_401)
                value_402 = _Cell("")
                _stmt_stack[-1].append(value_402)
                value_403 = _Cell(True)
                _stmt_stack[-1].append(value_403)
                value_404 = _Cell(True)
                _stmt_stack[-1].append(value_404)
                value_405 = local_t2p_l68990_7303952773_307
                value_406 = _Cell(value_405)
                _stmt_stack[-1].append(value_406)
                value_407 = local_t2p_l68988_3a617419cb_289
                value_408 = _Cell(value_407)
                _stmt_stack[-1].append(value_408)
                def value_409(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_b2da44606f2a.fn____npm_cache_packages_40d85676dee7ae0556_a5a8af2a2d(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_410 = capture0.get()
                        value_411 = _Cell(value_410)
                        value_412 = capture1.get()
                        value_413 = _Cell(value_412)
                        return value_409(value_411, value_413)
                    return _Function(unit_b2da44606f2a.fn____npm_cache_packages_40d85676dee7ae0556_a5a8af2a2d, invoke, clone, state._function_code(unit_b2da44606f2a.fn____npm_cache_packages_40d85676dee7ae0556_a5a8af2a2d), (state, capture0, capture1,))
                value_414 = _roots.keep(value_409(value_406, value_408))
                value_415 = _Cell(value_414)
                _stmt_stack[-1].append(value_415)
                value_416 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_400, value_401, value_402, value_403, value_404, value_415)
                _stmt_stack[-1].append(value_416)
                value_417 = _Cell(value_416)
                _stmt_stack[-1].append(value_417)
                value_418 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_399, value_417)
            except (_Return, _Thrown) as _stmt_error:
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
                value_419 = local_t2p_l68960_5e8c41edcc_37
                value_420 = _Cell(value_419)
                _stmt_stack[-1].append(value_420)
                value_421 = _Cell("ComponentDummy")
                _stmt_stack[-1].append(value_421)
                value_422 = _Cell(0.0)
                _stmt_stack[-1].append(value_422)
                value_423 = _Cell("")
                _stmt_stack[-1].append(value_423)
                value_424 = _Cell(True)
                _stmt_stack[-1].append(value_424)
                value_425 = _Cell(True)
                _stmt_stack[-1].append(value_425)
                def value_426():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_cb6774967185.fn____npm_cache_packages_40d85676dee7ae0556_ca2c7f2fee(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_426()
                    return _Function(unit_cb6774967185.fn____npm_cache_packages_40d85676dee7ae0556_ca2c7f2fee, invoke, clone, state._function_code(unit_cb6774967185.fn____npm_cache_packages_40d85676dee7ae0556_ca2c7f2fee), (state, ))
                value_427 = _roots.keep(value_426())
                value_428 = _Cell(value_427)
                _stmt_stack[-1].append(value_428)
                value_429 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_421, value_422, value_423, value_424, value_425, value_428)
                _stmt_stack[-1].append(value_429)
                value_430 = _Cell(value_429)
                _stmt_stack[-1].append(value_430)
                value_431 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_420, value_430)
            except (_Return, _Thrown) as _stmt_error:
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
                value_432 = local_t2p_l68961_682fe7b49c_46
                value_433 = _Cell(value_432)
                _stmt_stack[-1].append(value_433)
                value_434 = _Cell("PureComponent")
                _stmt_stack[-1].append(value_434)
                value_435 = _Cell(3.0)
                _stmt_stack[-1].append(value_435)
                value_436 = _Cell("")
                _stmt_stack[-1].append(value_436)
                value_437 = _Cell(True)
                _stmt_stack[-1].append(value_437)
                value_438 = _Cell(True)
                _stmt_stack[-1].append(value_438)
                value_439 = local_t2p_l68990_7303952773_307
                value_440 = _Cell(value_439)
                _stmt_stack[-1].append(value_440)
                value_441 = local_t2p_l68988_3a617419cb_289
                value_442 = _Cell(value_441)
                _stmt_stack[-1].append(value_442)
                def value_443(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_b2da44606f2a.fn____npm_cache_packages_40d85676dee7ae0556_4e2a9ca929(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_444 = capture0.get()
                        value_445 = _Cell(value_444)
                        value_446 = capture1.get()
                        value_447 = _Cell(value_446)
                        return value_443(value_445, value_447)
                    return _Function(unit_b2da44606f2a.fn____npm_cache_packages_40d85676dee7ae0556_4e2a9ca929, invoke, clone, state._function_code(unit_b2da44606f2a.fn____npm_cache_packages_40d85676dee7ae0556_4e2a9ca929), (state, capture0, capture1,))
                value_448 = _roots.keep(value_443(value_440, value_442))
                value_449 = _Cell(value_448)
                _stmt_stack[-1].append(value_449)
                value_450 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_434, value_435, value_436, value_437, value_438, value_449)
                _stmt_stack[-1].append(value_450)
                value_451 = _Cell(value_450)
                _stmt_stack[-1].append(value_451)
                value_452 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_433, value_451)
            except (_Return, _Thrown) as _stmt_error:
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
                value_453 = local_t2p_l68962_9f08ecb8b5_55
                value_454 = _Cell(value_453)
                _stmt_stack[-1].append(value_454)
                value_455 = _Cell("noop")
                _stmt_stack[-1].append(value_455)
                value_456 = _Cell(0.0)
                _stmt_stack[-1].append(value_456)
                value_457 = _Cell("")
                _stmt_stack[-1].append(value_457)
                value_458 = _Cell(True)
                _stmt_stack[-1].append(value_458)
                value_459 = _Cell(True)
                _stmt_stack[-1].append(value_459)
                def value_460():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b2da44606f2a.fn____npm_cache_packages_40d85676dee7ae0556_af3ba988f6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_460()
                    return _Function(unit_b2da44606f2a.fn____npm_cache_packages_40d85676dee7ae0556_af3ba988f6, invoke, clone, state._function_code(unit_b2da44606f2a.fn____npm_cache_packages_40d85676dee7ae0556_af3ba988f6), (state, ))
                value_461 = _roots.keep(value_460())
                value_462 = _Cell(value_461)
                _stmt_stack[-1].append(value_462)
                value_463 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_455, value_456, value_457, value_458, value_459, value_462)
                _stmt_stack[-1].append(value_463)
                value_464 = _Cell(value_463)
                _stmt_stack[-1].append(value_464)
                value_465 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_454, value_464)
            except (_Return, _Thrown) as _stmt_error:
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
                value_466 = local_t2p_l68963_ce17495d63_64
                value_467 = _Cell(value_466)
                _stmt_stack[-1].append(value_467)
                value_468 = _Cell("ReactElement")
                _stmt_stack[-1].append(value_468)
                value_469 = _Cell(3.0)
                _stmt_stack[-1].append(value_469)
                value_470 = _Cell("")
                _stmt_stack[-1].append(value_470)
                value_471 = _Cell(True)
                _stmt_stack[-1].append(value_471)
                value_472 = _Cell(True)
                _stmt_stack[-1].append(value_472)
                value_473 = local_t2p_l68974_7395e464ff_163
                value_474 = _Cell(value_473)
                _stmt_stack[-1].append(value_474)
                def value_475(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_3a0f796b655e.fn____npm_cache_packages_40d85676dee7ae0556_1f3358368b(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_476 = capture0.get()
                        value_477 = _Cell(value_476)
                        return value_475(value_477)
                    return _Function(unit_3a0f796b655e.fn____npm_cache_packages_40d85676dee7ae0556_1f3358368b, invoke, clone, state._function_code(unit_3a0f796b655e.fn____npm_cache_packages_40d85676dee7ae0556_1f3358368b), (state, capture0,))
                value_478 = _roots.keep(value_475(value_474))
                value_479 = _Cell(value_478)
                _stmt_stack[-1].append(value_479)
                value_480 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_468, value_469, value_470, value_471, value_472, value_479)
                _stmt_stack[-1].append(value_480)
                value_481 = _Cell(value_480)
                _stmt_stack[-1].append(value_481)
                value_482 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_467, value_481)
            except (_Return, _Thrown) as _stmt_error:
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
                value_483 = local_t2p_l68964_8bf44861e2_73
                value_484 = _Cell(value_483)
                _stmt_stack[-1].append(value_484)
                value_485 = _Cell("cloneAndReplaceKey")
                _stmt_stack[-1].append(value_485)
                value_486 = _Cell(2.0)
                _stmt_stack[-1].append(value_486)
                value_487 = _Cell("")
                _stmt_stack[-1].append(value_487)
                value_488 = _Cell(True)
                _stmt_stack[-1].append(value_488)
                value_489 = _Cell(True)
                _stmt_stack[-1].append(value_489)
                value_490 = local_t2p_l68963_ce17495d63_64
                value_491 = _Cell(value_490)
                _stmt_stack[-1].append(value_491)
                def value_492(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_090780a643c1.fn____npm_cache_packages_40d85676dee7ae0556_02a5f6995e(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_493 = capture0.get()
                        value_494 = _Cell(value_493)
                        return value_492(value_494)
                    return _Function(unit_090780a643c1.fn____npm_cache_packages_40d85676dee7ae0556_02a5f6995e, invoke, clone, state._function_code(unit_090780a643c1.fn____npm_cache_packages_40d85676dee7ae0556_02a5f6995e), (state, capture0,))
                value_495 = _roots.keep(value_492(value_491))
                value_496 = _Cell(value_495)
                _stmt_stack[-1].append(value_496)
                value_497 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_485, value_486, value_487, value_488, value_489, value_496)
                _stmt_stack[-1].append(value_497)
                value_498 = _Cell(value_497)
                _stmt_stack[-1].append(value_498)
                value_499 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_484, value_498)
            except (_Return, _Thrown) as _stmt_error:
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
                value_500 = local_t2p_l68965_88f46ca4c1_82
                value_501 = _Cell(value_500)
                _stmt_stack[-1].append(value_501)
                value_502 = _Cell("isValidElement")
                _stmt_stack[-1].append(value_502)
                value_503 = _Cell(1.0)
                _stmt_stack[-1].append(value_503)
                value_504 = _Cell("")
                _stmt_stack[-1].append(value_504)
                value_505 = _Cell(True)
                _stmt_stack[-1].append(value_505)
                value_506 = _Cell(True)
                _stmt_stack[-1].append(value_506)
                value_507 = local_t2p_l68974_7395e464ff_163
                value_508 = _Cell(value_507)
                _stmt_stack[-1].append(value_508)
                def value_509(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_3a0f796b655e.fn____npm_cache_packages_40d85676dee7ae0556_474b183ecb(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_510 = capture0.get()
                        value_511 = _Cell(value_510)
                        return value_509(value_511)
                    return _Function(unit_3a0f796b655e.fn____npm_cache_packages_40d85676dee7ae0556_474b183ecb, invoke, clone, state._function_code(unit_3a0f796b655e.fn____npm_cache_packages_40d85676dee7ae0556_474b183ecb), (state, capture0,))
                value_512 = _roots.keep(value_509(value_508))
                value_513 = _Cell(value_512)
                _stmt_stack[-1].append(value_513)
                value_514 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_502, value_503, value_504, value_505, value_506, value_513)
                _stmt_stack[-1].append(value_514)
                value_515 = _Cell(value_514)
                _stmt_stack[-1].append(value_515)
                value_516 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_501, value_515)
            except (_Return, _Thrown) as _stmt_error:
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
                value_517 = local_t2p_l68966_a1a007273b_91
                value_518 = _Cell(value_517)
                _stmt_stack[-1].append(value_518)
                value_519 = _Cell("escape")
                _stmt_stack[-1].append(value_519)
                value_520 = _Cell(1.0)
                _stmt_stack[-1].append(value_520)
                value_521 = _Cell("")
                _stmt_stack[-1].append(value_521)
                value_522 = _Cell(True)
                _stmt_stack[-1].append(value_522)
                value_523 = _Cell(True)
                _stmt_stack[-1].append(value_523)
                def value_524():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_1dc316610b36.fn____npm_cache_packages_40d85676dee7ae0556_359ea51b45(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_524()
                    return _Function(unit_1dc316610b36.fn____npm_cache_packages_40d85676dee7ae0556_359ea51b45, invoke, clone, state._function_code(unit_1dc316610b36.fn____npm_cache_packages_40d85676dee7ae0556_359ea51b45), (state, ))
                value_525 = _roots.keep(value_524())
                value_526 = _Cell(value_525)
                _stmt_stack[-1].append(value_526)
                value_527 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_519, value_520, value_521, value_522, value_523, value_526)
                _stmt_stack[-1].append(value_527)
                value_528 = _Cell(value_527)
                _stmt_stack[-1].append(value_528)
                value_529 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_518, value_528)
            except (_Return, _Thrown) as _stmt_error:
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
                value_530 = local_t2p_l68967_eb73bcc6ab_100
                value_531 = _Cell(value_530)
                _stmt_stack[-1].append(value_531)
                value_532 = _Cell("getElementKey")
                _stmt_stack[-1].append(value_532)
                value_533 = _Cell(2.0)
                _stmt_stack[-1].append(value_533)
                value_534 = _Cell("")
                _stmt_stack[-1].append(value_534)
                value_535 = _Cell(True)
                _stmt_stack[-1].append(value_535)
                value_536 = _Cell(True)
                _stmt_stack[-1].append(value_536)
                value_537 = local_t2p_l68966_a1a007273b_91
                value_538 = _Cell(value_537)
                _stmt_stack[-1].append(value_538)
                def value_539(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_b09022755016.fn____npm_cache_packages_40d85676dee7ae0556_86f32c01bf(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_540 = capture0.get()
                        value_541 = _Cell(value_540)
                        return value_539(value_541)
                    return _Function(unit_b09022755016.fn____npm_cache_packages_40d85676dee7ae0556_86f32c01bf, invoke, clone, state._function_code(unit_b09022755016.fn____npm_cache_packages_40d85676dee7ae0556_86f32c01bf), (state, capture0,))
                value_542 = _roots.keep(value_539(value_538))
                value_543 = _Cell(value_542)
                _stmt_stack[-1].append(value_543)
                value_544 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_532, value_533, value_534, value_535, value_536, value_543)
                _stmt_stack[-1].append(value_544)
                value_545 = _Cell(value_544)
                _stmt_stack[-1].append(value_545)
                value_546 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_531, value_545)
            except (_Return, _Thrown) as _stmt_error:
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
                value_547 = local_t2p_l68968_442fee9d49_109
                value_548 = _Cell(value_547)
                _stmt_stack[-1].append(value_548)
                value_549 = _Cell("resolveThenable")
                _stmt_stack[-1].append(value_549)
                value_550 = _Cell(1.0)
                _stmt_stack[-1].append(value_550)
                value_551 = _Cell("")
                _stmt_stack[-1].append(value_551)
                value_552 = _Cell(True)
                _stmt_stack[-1].append(value_552)
                value_553 = _Cell(True)
                _stmt_stack[-1].append(value_553)
                value_554 = local_t2p_l68962_9f08ecb8b5_55
                value_555 = _Cell(value_554)
                _stmt_stack[-1].append(value_555)
                def value_556(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_1dc316610b36.fn____npm_cache_packages_40d85676dee7ae0556_09ec1fc09b(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_557 = capture0.get()
                        value_558 = _Cell(value_557)
                        return value_556(value_558)
                    return _Function(unit_1dc316610b36.fn____npm_cache_packages_40d85676dee7ae0556_09ec1fc09b, invoke, clone, state._function_code(unit_1dc316610b36.fn____npm_cache_packages_40d85676dee7ae0556_09ec1fc09b), (state, capture0,))
                value_559 = _roots.keep(value_556(value_555))
                value_560 = _Cell(value_559)
                _stmt_stack[-1].append(value_560)
                value_561 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_549, value_550, value_551, value_552, value_553, value_560)
                _stmt_stack[-1].append(value_561)
                value_562 = _Cell(value_561)
                _stmt_stack[-1].append(value_562)
                value_563 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_548, value_562)
            except (_Return, _Thrown) as _stmt_error:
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
                value_564 = local_t2p_l68969_2b1780e0d1_118
                value_565 = _Cell(value_564)
                _stmt_stack[-1].append(value_565)
                value_566 = _Cell("mapIntoArray")
                _stmt_stack[-1].append(value_566)
                value_567 = _Cell(5.0)
                _stmt_stack[-1].append(value_567)
                value_568 = _Cell("")
                _stmt_stack[-1].append(value_568)
                value_569 = _Cell(True)
                _stmt_stack[-1].append(value_569)
                value_570 = _Cell(True)
                _stmt_stack[-1].append(value_570)
                value_571 = local_t2p_l68974_7395e464ff_163
                value_572 = _Cell(value_571)
                _stmt_stack[-1].append(value_572)
                value_573 = local_t2p_l68975_cb81a91415_172
                value_574 = _Cell(value_573)
                _stmt_stack[-1].append(value_574)
                value_575 = local_t2p_l68984_e026473286_253
                value_576 = _Cell(value_575)
                _stmt_stack[-1].append(value_576)
                value_577 = local_t2p_l68969_2b1780e0d1_118
                value_578 = _Cell(value_577)
                _stmt_stack[-1].append(value_578)
                value_579 = local_t2p_l68967_eb73bcc6ab_100
                value_580 = _Cell(value_579)
                _stmt_stack[-1].append(value_580)
                value_581 = local_t2p_l68992_165449494c_325
                value_582 = _Cell(value_581)
                _stmt_stack[-1].append(value_582)
                value_583 = local_t2p_l68995_68a653db93_352
                value_584 = _Cell(value_583)
                _stmt_stack[-1].append(value_584)
                value_585 = local_t2p_l68965_88f46ca4c1_82
                value_586 = _Cell(value_585)
                _stmt_stack[-1].append(value_586)
                value_587 = local_t2p_l68964_8bf44861e2_73
                value_588 = _Cell(value_587)
                _stmt_stack[-1].append(value_588)
                value_589 = local_t2p_l68958_eaac587f7c_19
                value_590 = _Cell(value_589)
                _stmt_stack[-1].append(value_590)
                value_591 = local_t2p_l68968_442fee9d49_109
                value_592 = _Cell(value_591)
                _stmt_stack[-1].append(value_592)
                def value_593(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11, argument12, argument13, argument14):
                        return unit_cb6774967185.fn____npm_cache_packages_40d85676dee7ae0556_1a9be9338c(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11), _Cell(argument12), _Cell(argument13), _Cell(argument14))
                    def clone():
                        value_594 = capture0.get()
                        value_595 = _Cell(value_594)
                        value_596 = capture1.get()
                        value_597 = _Cell(value_596)
                        value_598 = capture2.get()
                        value_599 = _Cell(value_598)
                        value_600 = capture3.get()
                        value_601 = _Cell(value_600)
                        value_602 = capture4.get()
                        value_603 = _Cell(value_602)
                        value_604 = capture5.get()
                        value_605 = _Cell(value_604)
                        value_606 = capture6.get()
                        value_607 = _Cell(value_606)
                        value_608 = capture7.get()
                        value_609 = _Cell(value_608)
                        value_610 = capture8.get()
                        value_611 = _Cell(value_610)
                        value_612 = capture9.get()
                        value_613 = _Cell(value_612)
                        value_614 = capture10.get()
                        value_615 = _Cell(value_614)
                        return value_593(value_595, value_597, value_599, value_601, value_603, value_605, value_607, value_609, value_611, value_613, value_615)
                    return _Function(unit_cb6774967185.fn____npm_cache_packages_40d85676dee7ae0556_1a9be9338c, invoke, clone, state._function_code(unit_cb6774967185.fn____npm_cache_packages_40d85676dee7ae0556_1a9be9338c), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_616 = _roots.keep(value_593(value_572, value_574, value_576, value_578, value_580, value_582, value_584, value_586, value_588, value_590, value_592))
                value_617 = _Cell(value_616)
                _stmt_stack[-1].append(value_617)
                value_618 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_566, value_567, value_568, value_569, value_570, value_617)
                _stmt_stack[-1].append(value_618)
                value_619 = _Cell(value_618)
                _stmt_stack[-1].append(value_619)
                value_620 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_565, value_619)
            except (_Return, _Thrown) as _stmt_error:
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
                value_621 = local_t2p_l68970_e1787bbe3d_127
                value_622 = _Cell(value_621)
                _stmt_stack[-1].append(value_622)
                value_623 = _Cell("mapChildren")
                _stmt_stack[-1].append(value_623)
                value_624 = _Cell(3.0)
                _stmt_stack[-1].append(value_624)
                value_625 = _Cell("")
                _stmt_stack[-1].append(value_625)
                value_626 = _Cell(True)
                _stmt_stack[-1].append(value_626)
                value_627 = _Cell(True)
                _stmt_stack[-1].append(value_627)
                value_628 = local_t2p_l68969_2b1780e0d1_118
                value_629 = _Cell(value_628)
                _stmt_stack[-1].append(value_629)
                def value_630(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_090780a643c1.fn____npm_cache_packages_40d85676dee7ae0556_3c2758c18d(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_631 = capture0.get()
                        value_632 = _Cell(value_631)
                        return value_630(value_632)
                    return _Function(unit_090780a643c1.fn____npm_cache_packages_40d85676dee7ae0556_3c2758c18d, invoke, clone, state._function_code(unit_090780a643c1.fn____npm_cache_packages_40d85676dee7ae0556_3c2758c18d), (state, capture0,))
                value_633 = _roots.keep(value_630(value_629))
                value_634 = _Cell(value_633)
                _stmt_stack[-1].append(value_634)
                value_635 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_623, value_624, value_625, value_626, value_627, value_634)
                _stmt_stack[-1].append(value_635)
                value_636 = _Cell(value_635)
                _stmt_stack[-1].append(value_636)
                value_637 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_622, value_636)
            except (_Return, _Thrown) as _stmt_error:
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
                value_638 = local_t2p_l68971_326a66f9a6_136
                value_639 = _Cell(value_638)
                _stmt_stack[-1].append(value_639)
                value_640 = _Cell("lazyInitializer")
                _stmt_stack[-1].append(value_640)
                value_641 = _Cell(1.0)
                _stmt_stack[-1].append(value_641)
                value_642 = _Cell("")
                _stmt_stack[-1].append(value_642)
                value_643 = _Cell(True)
                _stmt_stack[-1].append(value_643)
                value_644 = _Cell(True)
                _stmt_stack[-1].append(value_644)
                def value_645():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b09022755016.fn____npm_cache_packages_40d85676dee7ae0556_ea7541307d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_645()
                    return _Function(unit_b09022755016.fn____npm_cache_packages_40d85676dee7ae0556_ea7541307d, invoke, clone, state._function_code(unit_b09022755016.fn____npm_cache_packages_40d85676dee7ae0556_ea7541307d), (state, ))
                value_646 = _roots.keep(value_645())
                value_647 = _Cell(value_646)
                _stmt_stack[-1].append(value_647)
                value_648 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_640, value_641, value_642, value_643, value_644, value_647)
                _stmt_stack[-1].append(value_648)
                value_649 = _Cell(value_648)
                _stmt_stack[-1].append(value_649)
                value_650 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_639, value_649)
            except (_Return, _Thrown) as _stmt_error:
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
                value_651 = local_t2p_l68972_7a4ce6e35e_145
                value_652 = _Cell(value_651)
                _stmt_stack[-1].append(value_652)
                value_653 = _Cell("startTransition")
                _stmt_stack[-1].append(value_653)
                value_654 = _Cell(1.0)
                _stmt_stack[-1].append(value_654)
                value_655 = _Cell("")
                _stmt_stack[-1].append(value_655)
                value_656 = _Cell(True)
                _stmt_stack[-1].append(value_656)
                value_657 = _Cell(True)
                _stmt_stack[-1].append(value_657)
                value_658 = local_t2p_l68993_7091bc5e89_334
                value_659 = _Cell(value_658)
                _stmt_stack[-1].append(value_659)
                value_660 = local_t2p_l68962_9f08ecb8b5_55
                value_661 = _Cell(value_660)
                _stmt_stack[-1].append(value_661)
                value_662 = local_t2p_l68996_b36e8fed27_361
                value_663 = _Cell(value_662)
                _stmt_stack[-1].append(value_663)
                def value_664(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_cd40dbf1a1a1.fn____npm_cache_packages_40d85676dee7ae0556_a165d4a743(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_665 = capture0.get()
                        value_666 = _Cell(value_665)
                        value_667 = capture1.get()
                        value_668 = _Cell(value_667)
                        value_669 = capture2.get()
                        value_670 = _Cell(value_669)
                        return value_664(value_666, value_668, value_670)
                    return _Function(unit_cd40dbf1a1a1.fn____npm_cache_packages_40d85676dee7ae0556_a165d4a743, invoke, clone, state._function_code(unit_cd40dbf1a1a1.fn____npm_cache_packages_40d85676dee7ae0556_a165d4a743), (state, capture0, capture1, capture2,))
                value_671 = _roots.keep(value_664(value_659, value_661, value_663))
                value_672 = _Cell(value_671)
                _stmt_stack[-1].append(value_672)
                value_673 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_653, value_654, value_655, value_656, value_657, value_672)
                _stmt_stack[-1].append(value_673)
                value_674 = _Cell(value_673)
                _stmt_stack[-1].append(value_674)
                value_675 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_652, value_674)
            except (_Return, _Thrown) as _stmt_error:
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
                value_676 = local_t2p_l68973_393c008c31_154
                value_677 = _Cell(value_676)
                _stmt_stack[-1].append(value_677)
                value_678 = _Cell("addTransitionType")
                _stmt_stack[-1].append(value_678)
                value_679 = _Cell(1.0)
                _stmt_stack[-1].append(value_679)
                value_680 = _Cell("")
                _stmt_stack[-1].append(value_680)
                value_681 = _Cell(True)
                _stmt_stack[-1].append(value_681)
                value_682 = _Cell(True)
                _stmt_stack[-1].append(value_682)
                value_683 = local_t2p_l68993_7091bc5e89_334
                value_684 = _Cell(value_683)
                _stmt_stack[-1].append(value_684)
                value_685 = local_t2p_l68972_7a4ce6e35e_145
                value_686 = _Cell(value_685)
                _stmt_stack[-1].append(value_686)
                value_687 = local_t2p_l68973_393c008c31_154
                value_688 = _Cell(value_687)
                _stmt_stack[-1].append(value_688)
                def value_689(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_4f305b13f833.fn____npm_cache_packages_40d85676dee7ae0556_50038c3720(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_690 = capture0.get()
                        value_691 = _Cell(value_690)
                        value_692 = capture1.get()
                        value_693 = _Cell(value_692)
                        value_694 = capture2.get()
                        value_695 = _Cell(value_694)
                        return value_689(value_691, value_693, value_695)
                    return _Function(unit_4f305b13f833.fn____npm_cache_packages_40d85676dee7ae0556_50038c3720, invoke, clone, state._function_code(unit_4f305b13f833.fn____npm_cache_packages_40d85676dee7ae0556_50038c3720), (state, capture0, capture1, capture2,))
                value_696 = _roots.keep(value_689(value_684, value_686, value_688))
                value_697 = _Cell(value_696)
                _stmt_stack[-1].append(value_697)
                value_698 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_678, value_679, value_680, value_681, value_682, value_697)
                _stmt_stack[-1].append(value_698)
                value_699 = _Cell(value_698)
                _stmt_stack[-1].append(value_699)
                value_700 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_677, value_699)
            except (_Return, _Thrown) as _stmt_error:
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
                value_701 = local_t2p_l68974_7395e464ff_163
                value_702 = _Cell(value_701)
                _stmt_stack[-1].append(value_702)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_703 = _Cell("Symbol")
                        _stmt_stack[-1].append(value_703)
                        value_704 = _Cell(True)
                        _stmt_stack[-1].append(value_704)
                        value_705 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_703, value_704)
                        _stmt_stack[-1].append(value_705)
                        local_t2p_l68999_9bf5f57fa8_705 = value_705
                        _roots.scopes[-1].append(local_t2p_l68999_9bf5f57fa8_705)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_707 = local_t2p_l68999_9bf5f57fa8_705
                        value_708 = _storage._copy_722c8d56560652(value_707, False)
                        _stmt_stack[-1].append(value_708)
                        value_709 = _Cell(value_708)
                        _stmt_stack[-1].append(value_709)
                        value_710 = "for"
                        value_711 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_710,))
                        _stmt_stack[-1].append(value_711)
                        value_712 = _Cell(value_711)
                        _stmt_stack[-1].append(value_712)
                        value_713 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_709, value_712)
                        _stmt_stack[-1].append(value_713)
                        local_t2p_l69000_eb522c68a0_713 = value_713
                        _roots.scopes[-1].append(local_t2p_l69000_eb522c68a0_713)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_715 = local_t2p_l68999_9bf5f57fa8_705
                        value_716 = _storage._copy_722c8d56560652(value_715, False)
                        _stmt_stack[-1].append(value_716)
                        value_717 = _Cell(value_716)
                        _stmt_stack[-1].append(value_717)
                        value_718 = local_t2p_l69000_eb522c68a0_713
                        value_719 = _storage._copy_722c8d56560652(value_718, False)
                        _stmt_stack[-1].append(value_719)
                        value_720 = _Cell(value_719)
                        _stmt_stack[-1].append(value_720)
                        value_721 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_717, value_720)
                        _stmt_stack[-1].append(value_721)
                        local_t2p_l69001_9cde8a2a5e_721 = value_721
                        _roots.scopes[-1].append(local_t2p_l69001_9cde8a2a5e_721)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_723 = local_t2p_l69001_9cde8a2a5e_721
                    value_724 = _storage._copy_722c8d56560652(value_723, False)
                    _stmt_stack[-1].append(value_724)
                    value_725 = _Cell(value_724)
                    _stmt_stack[-1].append(value_725)
                    value_726 = local_t2p_l68999_9bf5f57fa8_705
                    value_727 = _storage._copy_722c8d56560652(value_726, False)
                    _stmt_stack[-1].append(value_727)
                    value_728 = _Cell(value_727)
                    _stmt_stack[-1].append(value_728)
                    value_729 = local_t2p_l69000_eb522c68a0_713
                    value_730 = _storage._copy_722c8d56560652(value_729, False)
                    _stmt_stack[-1].append(value_730)
                    value_731 = _Cell(value_730)
                    _stmt_stack[-1].append(value_731)
                    with _roots.heap.scope_context:
                        try:
                            value_732 = "react.transitional.element"
                            value_733 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_732,))
                            value_734 = _Cell(value_733)
                            value_735 = _Vector([value_734], 1)
                            local_t2p_l69002_2f75b984f1_735 = _roots.bind(_Cell(value_735))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_737 = _roots.keep(local_t2p_l69002_2f75b984f1_735)
                        value_738 = value_737
                    value_739 = _Cell(value_738)
                    _stmt_stack[-1].append(value_739)
                    value_740 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_725, value_728, value_731, value_739)
                    _stmt_stack[-1].append(value_740)
                    value_741 = value_740
                value_742 = _Cell(value_741)
                _stmt_stack[-1].append(value_742)
                value_743 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_702, value_742)
            except (_Return, _Thrown) as _stmt_error:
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
                value_744 = local_t2p_l68975_cb81a91415_172
                value_745 = _Cell(value_744)
                _stmt_stack[-1].append(value_745)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_746 = _Cell("Symbol")
                        _stmt_stack[-1].append(value_746)
                        value_747 = _Cell(True)
                        _stmt_stack[-1].append(value_747)
                        value_748 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_746, value_747)
                        _stmt_stack[-1].append(value_748)
                        local_t2p_l69003_4229e4d79c_748 = value_748
                        _roots.scopes[-1].append(local_t2p_l69003_4229e4d79c_748)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_750 = local_t2p_l69003_4229e4d79c_748
                        value_751 = _storage._copy_722c8d56560652(value_750, False)
                        _stmt_stack[-1].append(value_751)
                        value_752 = _Cell(value_751)
                        _stmt_stack[-1].append(value_752)
                        value_753 = "for"
                        value_754 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_753,))
                        _stmt_stack[-1].append(value_754)
                        value_755 = _Cell(value_754)
                        _stmt_stack[-1].append(value_755)
                        value_756 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_752, value_755)
                        _stmt_stack[-1].append(value_756)
                        local_t2p_l69004_7270c2290c_756 = value_756
                        _roots.scopes[-1].append(local_t2p_l69004_7270c2290c_756)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_758 = local_t2p_l69003_4229e4d79c_748
                        value_759 = _storage._copy_722c8d56560652(value_758, False)
                        _stmt_stack[-1].append(value_759)
                        value_760 = _Cell(value_759)
                        _stmt_stack[-1].append(value_760)
                        value_761 = local_t2p_l69004_7270c2290c_756
                        value_762 = _storage._copy_722c8d56560652(value_761, False)
                        _stmt_stack[-1].append(value_762)
                        value_763 = _Cell(value_762)
                        _stmt_stack[-1].append(value_763)
                        value_764 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_760, value_763)
                        _stmt_stack[-1].append(value_764)
                        local_t2p_l69005_f5ffa8a21c_764 = value_764
                        _roots.scopes[-1].append(local_t2p_l69005_f5ffa8a21c_764)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_766 = local_t2p_l69005_f5ffa8a21c_764
                    value_767 = _storage._copy_722c8d56560652(value_766, False)
                    _stmt_stack[-1].append(value_767)
                    value_768 = _Cell(value_767)
                    _stmt_stack[-1].append(value_768)
                    value_769 = local_t2p_l69003_4229e4d79c_748
                    value_770 = _storage._copy_722c8d56560652(value_769, False)
                    _stmt_stack[-1].append(value_770)
                    value_771 = _Cell(value_770)
                    _stmt_stack[-1].append(value_771)
                    value_772 = local_t2p_l69004_7270c2290c_756
                    value_773 = _storage._copy_722c8d56560652(value_772, False)
                    _stmt_stack[-1].append(value_773)
                    value_774 = _Cell(value_773)
                    _stmt_stack[-1].append(value_774)
                    with _roots.heap.scope_context:
                        try:
                            value_775 = "react.portal"
                            value_776 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_775,))
                            value_777 = _Cell(value_776)
                            value_778 = _Vector([value_777], 1)
                            local_t2p_l69006_8cbde9e3ca_778 = _roots.bind(_Cell(value_778))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_780 = _roots.keep(local_t2p_l69006_8cbde9e3ca_778)
                        value_781 = value_780
                    value_782 = _Cell(value_781)
                    _stmt_stack[-1].append(value_782)
                    value_783 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_768, value_771, value_774, value_782)
                    _stmt_stack[-1].append(value_783)
                    value_784 = value_783
                value_785 = _Cell(value_784)
                _stmt_stack[-1].append(value_785)
                value_786 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_745, value_785)
            except (_Return, _Thrown) as _stmt_error:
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
                value_787 = local_t2p_l68976_cbcdb89fb2_181
                value_788 = _Cell(value_787)
                _stmt_stack[-1].append(value_788)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_789 = _Cell("Symbol")
                        _stmt_stack[-1].append(value_789)
                        value_790 = _Cell(True)
                        _stmt_stack[-1].append(value_790)
                        value_791 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_789, value_790)
                        _stmt_stack[-1].append(value_791)
                        local_t2p_l69007_f1190e6d04_791 = value_791
                        _roots.scopes[-1].append(local_t2p_l69007_f1190e6d04_791)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_793 = local_t2p_l69007_f1190e6d04_791
                        value_794 = _storage._copy_722c8d56560652(value_793, False)
                        _stmt_stack[-1].append(value_794)
                        value_795 = _Cell(value_794)
                        _stmt_stack[-1].append(value_795)
                        value_796 = "for"
                        value_797 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_796,))
                        _stmt_stack[-1].append(value_797)
                        value_798 = _Cell(value_797)
                        _stmt_stack[-1].append(value_798)
                        value_799 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_795, value_798)
                        _stmt_stack[-1].append(value_799)
                        local_t2p_l69008_50a4179b79_799 = value_799
                        _roots.scopes[-1].append(local_t2p_l69008_50a4179b79_799)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_801 = local_t2p_l69007_f1190e6d04_791
                        value_802 = _storage._copy_722c8d56560652(value_801, False)
                        _stmt_stack[-1].append(value_802)
                        value_803 = _Cell(value_802)
                        _stmt_stack[-1].append(value_803)
                        value_804 = local_t2p_l69008_50a4179b79_799
                        value_805 = _storage._copy_722c8d56560652(value_804, False)
                        _stmt_stack[-1].append(value_805)
                        value_806 = _Cell(value_805)
                        _stmt_stack[-1].append(value_806)
                        value_807 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_803, value_806)
                        _stmt_stack[-1].append(value_807)
                        local_t2p_l69009_c7bc05543b_807 = value_807
                        _roots.scopes[-1].append(local_t2p_l69009_c7bc05543b_807)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_809 = local_t2p_l69009_c7bc05543b_807
                    value_810 = _storage._copy_722c8d56560652(value_809, False)
                    _stmt_stack[-1].append(value_810)
                    value_811 = _Cell(value_810)
                    _stmt_stack[-1].append(value_811)
                    value_812 = local_t2p_l69007_f1190e6d04_791
                    value_813 = _storage._copy_722c8d56560652(value_812, False)
                    _stmt_stack[-1].append(value_813)
                    value_814 = _Cell(value_813)
                    _stmt_stack[-1].append(value_814)
                    value_815 = local_t2p_l69008_50a4179b79_799
                    value_816 = _storage._copy_722c8d56560652(value_815, False)
                    _stmt_stack[-1].append(value_816)
                    value_817 = _Cell(value_816)
                    _stmt_stack[-1].append(value_817)
                    with _roots.heap.scope_context:
                        try:
                            value_818 = "react.fragment"
                            value_819 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_818,))
                            value_820 = _Cell(value_819)
                            value_821 = _Vector([value_820], 1)
                            local_t2p_l69010_35436ca7b6_821 = _roots.bind(_Cell(value_821))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_823 = _roots.keep(local_t2p_l69010_35436ca7b6_821)
                        value_824 = value_823
                    value_825 = _Cell(value_824)
                    _stmt_stack[-1].append(value_825)
                    value_826 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_811, value_814, value_817, value_825)
                    _stmt_stack[-1].append(value_826)
                    value_827 = value_826
                value_828 = _Cell(value_827)
                _stmt_stack[-1].append(value_828)
                value_829 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_788, value_828)
            except (_Return, _Thrown) as _stmt_error:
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
                value_830 = local_t2p_l68977_fddb78b366_190
                value_831 = _Cell(value_830)
                _stmt_stack[-1].append(value_831)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_832 = _Cell("Symbol")
                        _stmt_stack[-1].append(value_832)
                        value_833 = _Cell(True)
                        _stmt_stack[-1].append(value_833)
                        value_834 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_832, value_833)
                        _stmt_stack[-1].append(value_834)
                        local_t2p_l69011_746e4a02f5_834 = value_834
                        _roots.scopes[-1].append(local_t2p_l69011_746e4a02f5_834)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_836 = local_t2p_l69011_746e4a02f5_834
                        value_837 = _storage._copy_722c8d56560652(value_836, False)
                        _stmt_stack[-1].append(value_837)
                        value_838 = _Cell(value_837)
                        _stmt_stack[-1].append(value_838)
                        value_839 = "for"
                        value_840 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_839,))
                        _stmt_stack[-1].append(value_840)
                        value_841 = _Cell(value_840)
                        _stmt_stack[-1].append(value_841)
                        value_842 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_838, value_841)
                        _stmt_stack[-1].append(value_842)
                        local_t2p_l69012_ca6b489cc8_842 = value_842
                        _roots.scopes[-1].append(local_t2p_l69012_ca6b489cc8_842)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_844 = local_t2p_l69011_746e4a02f5_834
                        value_845 = _storage._copy_722c8d56560652(value_844, False)
                        _stmt_stack[-1].append(value_845)
                        value_846 = _Cell(value_845)
                        _stmt_stack[-1].append(value_846)
                        value_847 = local_t2p_l69012_ca6b489cc8_842
                        value_848 = _storage._copy_722c8d56560652(value_847, False)
                        _stmt_stack[-1].append(value_848)
                        value_849 = _Cell(value_848)
                        _stmt_stack[-1].append(value_849)
                        value_850 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_846, value_849)
                        _stmt_stack[-1].append(value_850)
                        local_t2p_l69013_ba1ac98755_850 = value_850
                        _roots.scopes[-1].append(local_t2p_l69013_ba1ac98755_850)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_852 = local_t2p_l69013_ba1ac98755_850
                    value_853 = _storage._copy_722c8d56560652(value_852, False)
                    _stmt_stack[-1].append(value_853)
                    value_854 = _Cell(value_853)
                    _stmt_stack[-1].append(value_854)
                    value_855 = local_t2p_l69011_746e4a02f5_834
                    value_856 = _storage._copy_722c8d56560652(value_855, False)
                    _stmt_stack[-1].append(value_856)
                    value_857 = _Cell(value_856)
                    _stmt_stack[-1].append(value_857)
                    value_858 = local_t2p_l69012_ca6b489cc8_842
                    value_859 = _storage._copy_722c8d56560652(value_858, False)
                    _stmt_stack[-1].append(value_859)
                    value_860 = _Cell(value_859)
                    _stmt_stack[-1].append(value_860)
                    with _roots.heap.scope_context:
                        try:
                            value_861 = "react.strict_mode"
                            value_862 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_861,))
                            value_863 = _Cell(value_862)
                            value_864 = _Vector([value_863], 1)
                            local_t2p_l69014_c6d6d08168_864 = _roots.bind(_Cell(value_864))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_866 = _roots.keep(local_t2p_l69014_c6d6d08168_864)
                        value_867 = value_866
                    value_868 = _Cell(value_867)
                    _stmt_stack[-1].append(value_868)
                    value_869 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_854, value_857, value_860, value_868)
                    _stmt_stack[-1].append(value_869)
                    value_870 = value_869
                value_871 = _Cell(value_870)
                _stmt_stack[-1].append(value_871)
                value_872 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_831, value_871)
            except (_Return, _Thrown) as _stmt_error:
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
                value_873 = local_t2p_l68978_c3235f33f5_199
                value_874 = _Cell(value_873)
                _stmt_stack[-1].append(value_874)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_875 = _Cell("Symbol")
                        _stmt_stack[-1].append(value_875)
                        value_876 = _Cell(True)
                        _stmt_stack[-1].append(value_876)
                        value_877 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_875, value_876)
                        _stmt_stack[-1].append(value_877)
                        local_t2p_l69015_0388a07b58_877 = value_877
                        _roots.scopes[-1].append(local_t2p_l69015_0388a07b58_877)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_879 = local_t2p_l69015_0388a07b58_877
                        value_880 = _storage._copy_722c8d56560652(value_879, False)
                        _stmt_stack[-1].append(value_880)
                        value_881 = _Cell(value_880)
                        _stmt_stack[-1].append(value_881)
                        value_882 = "for"
                        value_883 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_882,))
                        _stmt_stack[-1].append(value_883)
                        value_884 = _Cell(value_883)
                        _stmt_stack[-1].append(value_884)
                        value_885 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_881, value_884)
                        _stmt_stack[-1].append(value_885)
                        local_t2p_l69016_1d7fe16cd4_885 = value_885
                        _roots.scopes[-1].append(local_t2p_l69016_1d7fe16cd4_885)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_887 = local_t2p_l69015_0388a07b58_877
                        value_888 = _storage._copy_722c8d56560652(value_887, False)
                        _stmt_stack[-1].append(value_888)
                        value_889 = _Cell(value_888)
                        _stmt_stack[-1].append(value_889)
                        value_890 = local_t2p_l69016_1d7fe16cd4_885
                        value_891 = _storage._copy_722c8d56560652(value_890, False)
                        _stmt_stack[-1].append(value_891)
                        value_892 = _Cell(value_891)
                        _stmt_stack[-1].append(value_892)
                        value_893 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_889, value_892)
                        _stmt_stack[-1].append(value_893)
                        local_t2p_l69017_544437232e_893 = value_893
                        _roots.scopes[-1].append(local_t2p_l69017_544437232e_893)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_895 = local_t2p_l69017_544437232e_893
                    value_896 = _storage._copy_722c8d56560652(value_895, False)
                    _stmt_stack[-1].append(value_896)
                    value_897 = _Cell(value_896)
                    _stmt_stack[-1].append(value_897)
                    value_898 = local_t2p_l69015_0388a07b58_877
                    value_899 = _storage._copy_722c8d56560652(value_898, False)
                    _stmt_stack[-1].append(value_899)
                    value_900 = _Cell(value_899)
                    _stmt_stack[-1].append(value_900)
                    value_901 = local_t2p_l69016_1d7fe16cd4_885
                    value_902 = _storage._copy_722c8d56560652(value_901, False)
                    _stmt_stack[-1].append(value_902)
                    value_903 = _Cell(value_902)
                    _stmt_stack[-1].append(value_903)
                    with _roots.heap.scope_context:
                        try:
                            value_904 = "react.profiler"
                            value_905 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_904,))
                            value_906 = _Cell(value_905)
                            value_907 = _Vector([value_906], 1)
                            local_t2p_l69018_9fb6afed0a_907 = _roots.bind(_Cell(value_907))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_909 = _roots.keep(local_t2p_l69018_9fb6afed0a_907)
                        value_910 = value_909
                    value_911 = _Cell(value_910)
                    _stmt_stack[-1].append(value_911)
                    value_912 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_897, value_900, value_903, value_911)
                    _stmt_stack[-1].append(value_912)
                    value_913 = value_912
                value_914 = _Cell(value_913)
                _stmt_stack[-1].append(value_914)
                value_915 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_874, value_914)
            except (_Return, _Thrown) as _stmt_error:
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
                value_916 = local_t2p_l68979_885d41ca1e_208
                value_917 = _Cell(value_916)
                _stmt_stack[-1].append(value_917)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_918 = _Cell("Symbol")
                        _stmt_stack[-1].append(value_918)
                        value_919 = _Cell(True)
                        _stmt_stack[-1].append(value_919)
                        value_920 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_918, value_919)
                        _stmt_stack[-1].append(value_920)
                        local_t2p_l69019_2a2d304663_920 = value_920
                        _roots.scopes[-1].append(local_t2p_l69019_2a2d304663_920)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_922 = local_t2p_l69019_2a2d304663_920
                        value_923 = _storage._copy_722c8d56560652(value_922, False)
                        _stmt_stack[-1].append(value_923)
                        value_924 = _Cell(value_923)
                        _stmt_stack[-1].append(value_924)
                        value_925 = "for"
                        value_926 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_925,))
                        _stmt_stack[-1].append(value_926)
                        value_927 = _Cell(value_926)
                        _stmt_stack[-1].append(value_927)
                        value_928 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_924, value_927)
                        _stmt_stack[-1].append(value_928)
                        local_t2p_l69020_bcf494517d_928 = value_928
                        _roots.scopes[-1].append(local_t2p_l69020_bcf494517d_928)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_930 = local_t2p_l69019_2a2d304663_920
                        value_931 = _storage._copy_722c8d56560652(value_930, False)
                        _stmt_stack[-1].append(value_931)
                        value_932 = _Cell(value_931)
                        _stmt_stack[-1].append(value_932)
                        value_933 = local_t2p_l69020_bcf494517d_928
                        value_934 = _storage._copy_722c8d56560652(value_933, False)
                        _stmt_stack[-1].append(value_934)
                        value_935 = _Cell(value_934)
                        _stmt_stack[-1].append(value_935)
                        value_936 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_932, value_935)
                        _stmt_stack[-1].append(value_936)
                        local_t2p_l69021_b73f85c679_936 = value_936
                        _roots.scopes[-1].append(local_t2p_l69021_b73f85c679_936)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_938 = local_t2p_l69021_b73f85c679_936
                    value_939 = _storage._copy_722c8d56560652(value_938, False)
                    _stmt_stack[-1].append(value_939)
                    value_940 = _Cell(value_939)
                    _stmt_stack[-1].append(value_940)
                    value_941 = local_t2p_l69019_2a2d304663_920
                    value_942 = _storage._copy_722c8d56560652(value_941, False)
                    _stmt_stack[-1].append(value_942)
                    value_943 = _Cell(value_942)
                    _stmt_stack[-1].append(value_943)
                    value_944 = local_t2p_l69020_bcf494517d_928
                    value_945 = _storage._copy_722c8d56560652(value_944, False)
                    _stmt_stack[-1].append(value_945)
                    value_946 = _Cell(value_945)
                    _stmt_stack[-1].append(value_946)
                    with _roots.heap.scope_context:
                        try:
                            value_947 = "react.consumer"
                            value_948 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_947,))
                            value_949 = _Cell(value_948)
                            value_950 = _Vector([value_949], 1)
                            local_t2p_l69022_907f068486_950 = _roots.bind(_Cell(value_950))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_952 = _roots.keep(local_t2p_l69022_907f068486_950)
                        value_953 = value_952
                    value_954 = _Cell(value_953)
                    _stmt_stack[-1].append(value_954)
                    value_955 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_940, value_943, value_946, value_954)
                    _stmt_stack[-1].append(value_955)
                    value_956 = value_955
                value_957 = _Cell(value_956)
                _stmt_stack[-1].append(value_957)
                value_958 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_917, value_957)
            except (_Return, _Thrown) as _stmt_error:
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
                value_959 = local_t2p_l68980_c3135237db_217
                value_960 = _Cell(value_959)
                _stmt_stack[-1].append(value_960)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_961 = _Cell("Symbol")
                        _stmt_stack[-1].append(value_961)
                        value_962 = _Cell(True)
                        _stmt_stack[-1].append(value_962)
                        value_963 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_961, value_962)
                        _stmt_stack[-1].append(value_963)
                        local_t2p_l69023_d0972a3fd6_963 = value_963
                        _roots.scopes[-1].append(local_t2p_l69023_d0972a3fd6_963)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_965 = local_t2p_l69023_d0972a3fd6_963
                        value_966 = _storage._copy_722c8d56560652(value_965, False)
                        _stmt_stack[-1].append(value_966)
                        value_967 = _Cell(value_966)
                        _stmt_stack[-1].append(value_967)
                        value_968 = "for"
                        value_969 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_968,))
                        _stmt_stack[-1].append(value_969)
                        value_970 = _Cell(value_969)
                        _stmt_stack[-1].append(value_970)
                        value_971 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_967, value_970)
                        _stmt_stack[-1].append(value_971)
                        local_t2p_l69024_00c5ab0552_971 = value_971
                        _roots.scopes[-1].append(local_t2p_l69024_00c5ab0552_971)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_973 = local_t2p_l69023_d0972a3fd6_963
                        value_974 = _storage._copy_722c8d56560652(value_973, False)
                        _stmt_stack[-1].append(value_974)
                        value_975 = _Cell(value_974)
                        _stmt_stack[-1].append(value_975)
                        value_976 = local_t2p_l69024_00c5ab0552_971
                        value_977 = _storage._copy_722c8d56560652(value_976, False)
                        _stmt_stack[-1].append(value_977)
                        value_978 = _Cell(value_977)
                        _stmt_stack[-1].append(value_978)
                        value_979 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_975, value_978)
                        _stmt_stack[-1].append(value_979)
                        local_t2p_l69025_492e8daadf_979 = value_979
                        _roots.scopes[-1].append(local_t2p_l69025_492e8daadf_979)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_981 = local_t2p_l69025_492e8daadf_979
                    value_982 = _storage._copy_722c8d56560652(value_981, False)
                    _stmt_stack[-1].append(value_982)
                    value_983 = _Cell(value_982)
                    _stmt_stack[-1].append(value_983)
                    value_984 = local_t2p_l69023_d0972a3fd6_963
                    value_985 = _storage._copy_722c8d56560652(value_984, False)
                    _stmt_stack[-1].append(value_985)
                    value_986 = _Cell(value_985)
                    _stmt_stack[-1].append(value_986)
                    value_987 = local_t2p_l69024_00c5ab0552_971
                    value_988 = _storage._copy_722c8d56560652(value_987, False)
                    _stmt_stack[-1].append(value_988)
                    value_989 = _Cell(value_988)
                    _stmt_stack[-1].append(value_989)
                    with _roots.heap.scope_context:
                        try:
                            value_990 = "react.context"
                            value_991 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_990,))
                            value_992 = _Cell(value_991)
                            value_993 = _Vector([value_992], 1)
                            local_t2p_l69026_d0bc3f65e9_993 = _roots.bind(_Cell(value_993))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_995 = _roots.keep(local_t2p_l69026_d0bc3f65e9_993)
                        value_996 = value_995
                    value_997 = _Cell(value_996)
                    _stmt_stack[-1].append(value_997)
                    value_998 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_983, value_986, value_989, value_997)
                    _stmt_stack[-1].append(value_998)
                    value_999 = value_998
                value_1000 = _Cell(value_999)
                _stmt_stack[-1].append(value_1000)
                value_1001 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_960, value_1000)
            except (_Return, _Thrown) as _stmt_error:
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
                value_1002 = local_t2p_l68981_4bb773bf63_226
                value_1003 = _Cell(value_1002)
                _stmt_stack[-1].append(value_1003)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1004 = _Cell("Symbol")
                        _stmt_stack[-1].append(value_1004)
                        value_1005 = _Cell(True)
                        _stmt_stack[-1].append(value_1005)
                        value_1006 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_1004, value_1005)
                        _stmt_stack[-1].append(value_1006)
                        local_t2p_l69027_1bae19582a_1006 = value_1006
                        _roots.scopes[-1].append(local_t2p_l69027_1bae19582a_1006)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1008 = local_t2p_l69027_1bae19582a_1006
                        value_1009 = _storage._copy_722c8d56560652(value_1008, False)
                        _stmt_stack[-1].append(value_1009)
                        value_1010 = _Cell(value_1009)
                        _stmt_stack[-1].append(value_1010)
                        value_1011 = "for"
                        value_1012 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1011,))
                        _stmt_stack[-1].append(value_1012)
                        value_1013 = _Cell(value_1012)
                        _stmt_stack[-1].append(value_1013)
                        value_1014 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_1010, value_1013)
                        _stmt_stack[-1].append(value_1014)
                        local_t2p_l69028_b9e43578c3_1014 = value_1014
                        _roots.scopes[-1].append(local_t2p_l69028_b9e43578c3_1014)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1016 = local_t2p_l69027_1bae19582a_1006
                        value_1017 = _storage._copy_722c8d56560652(value_1016, False)
                        _stmt_stack[-1].append(value_1017)
                        value_1018 = _Cell(value_1017)
                        _stmt_stack[-1].append(value_1018)
                        value_1019 = local_t2p_l69028_b9e43578c3_1014
                        value_1020 = _storage._copy_722c8d56560652(value_1019, False)
                        _stmt_stack[-1].append(value_1020)
                        value_1021 = _Cell(value_1020)
                        _stmt_stack[-1].append(value_1021)
                        value_1022 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_1018, value_1021)
                        _stmt_stack[-1].append(value_1022)
                        local_t2p_l69029_8e41d394a0_1022 = value_1022
                        _roots.scopes[-1].append(local_t2p_l69029_8e41d394a0_1022)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1024 = local_t2p_l69029_8e41d394a0_1022
                    value_1025 = _storage._copy_722c8d56560652(value_1024, False)
                    _stmt_stack[-1].append(value_1025)
                    value_1026 = _Cell(value_1025)
                    _stmt_stack[-1].append(value_1026)
                    value_1027 = local_t2p_l69027_1bae19582a_1006
                    value_1028 = _storage._copy_722c8d56560652(value_1027, False)
                    _stmt_stack[-1].append(value_1028)
                    value_1029 = _Cell(value_1028)
                    _stmt_stack[-1].append(value_1029)
                    value_1030 = local_t2p_l69028_b9e43578c3_1014
                    value_1031 = _storage._copy_722c8d56560652(value_1030, False)
                    _stmt_stack[-1].append(value_1031)
                    value_1032 = _Cell(value_1031)
                    _stmt_stack[-1].append(value_1032)
                    with _roots.heap.scope_context:
                        try:
                            value_1033 = "react.forward_ref"
                            value_1034 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1033,))
                            value_1035 = _Cell(value_1034)
                            value_1036 = _Vector([value_1035], 1)
                            local_t2p_l69030_199e1ba377_1036 = _roots.bind(_Cell(value_1036))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1038 = _roots.keep(local_t2p_l69030_199e1ba377_1036)
                        value_1039 = value_1038
                    value_1040 = _Cell(value_1039)
                    _stmt_stack[-1].append(value_1040)
                    value_1041 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_1026, value_1029, value_1032, value_1040)
                    _stmt_stack[-1].append(value_1041)
                    value_1042 = value_1041
                value_1043 = _Cell(value_1042)
                _stmt_stack[-1].append(value_1043)
                value_1044 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1003, value_1043)
            except (_Return, _Thrown) as _stmt_error:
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
                value_1045 = local_t2p_l68982_254e0015f7_235
                value_1046 = _Cell(value_1045)
                _stmt_stack[-1].append(value_1046)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1047 = _Cell("Symbol")
                        _stmt_stack[-1].append(value_1047)
                        value_1048 = _Cell(True)
                        _stmt_stack[-1].append(value_1048)
                        value_1049 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_1047, value_1048)
                        _stmt_stack[-1].append(value_1049)
                        local_t2p_l69031_16682ec2cf_1049 = value_1049
                        _roots.scopes[-1].append(local_t2p_l69031_16682ec2cf_1049)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1051 = local_t2p_l69031_16682ec2cf_1049
                        value_1052 = _storage._copy_722c8d56560652(value_1051, False)
                        _stmt_stack[-1].append(value_1052)
                        value_1053 = _Cell(value_1052)
                        _stmt_stack[-1].append(value_1053)
                        value_1054 = "for"
                        value_1055 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1054,))
                        _stmt_stack[-1].append(value_1055)
                        value_1056 = _Cell(value_1055)
                        _stmt_stack[-1].append(value_1056)
                        value_1057 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_1053, value_1056)
                        _stmt_stack[-1].append(value_1057)
                        local_t2p_l69032_fe816b502f_1057 = value_1057
                        _roots.scopes[-1].append(local_t2p_l69032_fe816b502f_1057)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1059 = local_t2p_l69031_16682ec2cf_1049
                        value_1060 = _storage._copy_722c8d56560652(value_1059, False)
                        _stmt_stack[-1].append(value_1060)
                        value_1061 = _Cell(value_1060)
                        _stmt_stack[-1].append(value_1061)
                        value_1062 = local_t2p_l69032_fe816b502f_1057
                        value_1063 = _storage._copy_722c8d56560652(value_1062, False)
                        _stmt_stack[-1].append(value_1063)
                        value_1064 = _Cell(value_1063)
                        _stmt_stack[-1].append(value_1064)
                        value_1065 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_1061, value_1064)
                        _stmt_stack[-1].append(value_1065)
                        local_t2p_l69033_786a3126b6_1065 = value_1065
                        _roots.scopes[-1].append(local_t2p_l69033_786a3126b6_1065)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1067 = local_t2p_l69033_786a3126b6_1065
                    value_1068 = _storage._copy_722c8d56560652(value_1067, False)
                    _stmt_stack[-1].append(value_1068)
                    value_1069 = _Cell(value_1068)
                    _stmt_stack[-1].append(value_1069)
                    value_1070 = local_t2p_l69031_16682ec2cf_1049
                    value_1071 = _storage._copy_722c8d56560652(value_1070, False)
                    _stmt_stack[-1].append(value_1071)
                    value_1072 = _Cell(value_1071)
                    _stmt_stack[-1].append(value_1072)
                    value_1073 = local_t2p_l69032_fe816b502f_1057
                    value_1074 = _storage._copy_722c8d56560652(value_1073, False)
                    _stmt_stack[-1].append(value_1074)
                    value_1075 = _Cell(value_1074)
                    _stmt_stack[-1].append(value_1075)
                    with _roots.heap.scope_context:
                        try:
                            value_1076 = "react.suspense"
                            value_1077 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1076,))
                            value_1078 = _Cell(value_1077)
                            value_1079 = _Vector([value_1078], 1)
                            local_t2p_l69034_07c0fa4885_1079 = _roots.bind(_Cell(value_1079))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1081 = _roots.keep(local_t2p_l69034_07c0fa4885_1079)
                        value_1082 = value_1081
                    value_1083 = _Cell(value_1082)
                    _stmt_stack[-1].append(value_1083)
                    value_1084 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_1069, value_1072, value_1075, value_1083)
                    _stmt_stack[-1].append(value_1084)
                    value_1085 = value_1084
                value_1086 = _Cell(value_1085)
                _stmt_stack[-1].append(value_1086)
                value_1087 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1046, value_1086)
            except (_Return, _Thrown) as _stmt_error:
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
                value_1088 = local_t2p_l68983_c9a803ec48_244
                value_1089 = _Cell(value_1088)
                _stmt_stack[-1].append(value_1089)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1090 = _Cell("Symbol")
                        _stmt_stack[-1].append(value_1090)
                        value_1091 = _Cell(True)
                        _stmt_stack[-1].append(value_1091)
                        value_1092 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_1090, value_1091)
                        _stmt_stack[-1].append(value_1092)
                        local_t2p_l69035_a334a5cfeb_1092 = value_1092
                        _roots.scopes[-1].append(local_t2p_l69035_a334a5cfeb_1092)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1094 = local_t2p_l69035_a334a5cfeb_1092
                        value_1095 = _storage._copy_722c8d56560652(value_1094, False)
                        _stmt_stack[-1].append(value_1095)
                        value_1096 = _Cell(value_1095)
                        _stmt_stack[-1].append(value_1096)
                        value_1097 = "for"
                        value_1098 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1097,))
                        _stmt_stack[-1].append(value_1098)
                        value_1099 = _Cell(value_1098)
                        _stmt_stack[-1].append(value_1099)
                        value_1100 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_1096, value_1099)
                        _stmt_stack[-1].append(value_1100)
                        local_t2p_l69036_353349a4da_1100 = value_1100
                        _roots.scopes[-1].append(local_t2p_l69036_353349a4da_1100)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1102 = local_t2p_l69035_a334a5cfeb_1092
                        value_1103 = _storage._copy_722c8d56560652(value_1102, False)
                        _stmt_stack[-1].append(value_1103)
                        value_1104 = _Cell(value_1103)
                        _stmt_stack[-1].append(value_1104)
                        value_1105 = local_t2p_l69036_353349a4da_1100
                        value_1106 = _storage._copy_722c8d56560652(value_1105, False)
                        _stmt_stack[-1].append(value_1106)
                        value_1107 = _Cell(value_1106)
                        _stmt_stack[-1].append(value_1107)
                        value_1108 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_1104, value_1107)
                        _stmt_stack[-1].append(value_1108)
                        local_t2p_l69037_d394936b48_1108 = value_1108
                        _roots.scopes[-1].append(local_t2p_l69037_d394936b48_1108)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1110 = local_t2p_l69037_d394936b48_1108
                    value_1111 = _storage._copy_722c8d56560652(value_1110, False)
                    _stmt_stack[-1].append(value_1111)
                    value_1112 = _Cell(value_1111)
                    _stmt_stack[-1].append(value_1112)
                    value_1113 = local_t2p_l69035_a334a5cfeb_1092
                    value_1114 = _storage._copy_722c8d56560652(value_1113, False)
                    _stmt_stack[-1].append(value_1114)
                    value_1115 = _Cell(value_1114)
                    _stmt_stack[-1].append(value_1115)
                    value_1116 = local_t2p_l69036_353349a4da_1100
                    value_1117 = _storage._copy_722c8d56560652(value_1116, False)
                    _stmt_stack[-1].append(value_1117)
                    value_1118 = _Cell(value_1117)
                    _stmt_stack[-1].append(value_1118)
                    with _roots.heap.scope_context:
                        try:
                            value_1119 = "react.memo"
                            value_1120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1119,))
                            value_1121 = _Cell(value_1120)
                            value_1122 = _Vector([value_1121], 1)
                            local_t2p_l69038_576373e633_1122 = _roots.bind(_Cell(value_1122))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1124 = _roots.keep(local_t2p_l69038_576373e633_1122)
                        value_1125 = value_1124
                    value_1126 = _Cell(value_1125)
                    _stmt_stack[-1].append(value_1126)
                    value_1127 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_1112, value_1115, value_1118, value_1126)
                    _stmt_stack[-1].append(value_1127)
                    value_1128 = value_1127
                value_1129 = _Cell(value_1128)
                _stmt_stack[-1].append(value_1129)
                value_1130 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1089, value_1129)
            except (_Return, _Thrown) as _stmt_error:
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
                value_1131 = local_t2p_l68984_e026473286_253
                value_1132 = _Cell(value_1131)
                _stmt_stack[-1].append(value_1132)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1133 = _Cell("Symbol")
                        _stmt_stack[-1].append(value_1133)
                        value_1134 = _Cell(True)
                        _stmt_stack[-1].append(value_1134)
                        value_1135 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_1133, value_1134)
                        _stmt_stack[-1].append(value_1135)
                        local_t2p_l69039_7112cc4e45_1135 = value_1135
                        _roots.scopes[-1].append(local_t2p_l69039_7112cc4e45_1135)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1137 = local_t2p_l69039_7112cc4e45_1135
                        value_1138 = _storage._copy_722c8d56560652(value_1137, False)
                        _stmt_stack[-1].append(value_1138)
                        value_1139 = _Cell(value_1138)
                        _stmt_stack[-1].append(value_1139)
                        value_1140 = "for"
                        value_1141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1140,))
                        _stmt_stack[-1].append(value_1141)
                        value_1142 = _Cell(value_1141)
                        _stmt_stack[-1].append(value_1142)
                        value_1143 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_1139, value_1142)
                        _stmt_stack[-1].append(value_1143)
                        local_t2p_l69040_90928b3cff_1143 = value_1143
                        _roots.scopes[-1].append(local_t2p_l69040_90928b3cff_1143)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1145 = local_t2p_l69039_7112cc4e45_1135
                        value_1146 = _storage._copy_722c8d56560652(value_1145, False)
                        _stmt_stack[-1].append(value_1146)
                        value_1147 = _Cell(value_1146)
                        _stmt_stack[-1].append(value_1147)
                        value_1148 = local_t2p_l69040_90928b3cff_1143
                        value_1149 = _storage._copy_722c8d56560652(value_1148, False)
                        _stmt_stack[-1].append(value_1149)
                        value_1150 = _Cell(value_1149)
                        _stmt_stack[-1].append(value_1150)
                        value_1151 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_1147, value_1150)
                        _stmt_stack[-1].append(value_1151)
                        local_t2p_l69041_4eb13a0022_1151 = value_1151
                        _roots.scopes[-1].append(local_t2p_l69041_4eb13a0022_1151)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1153 = local_t2p_l69041_4eb13a0022_1151
                    value_1154 = _storage._copy_722c8d56560652(value_1153, False)
                    _stmt_stack[-1].append(value_1154)
                    value_1155 = _Cell(value_1154)
                    _stmt_stack[-1].append(value_1155)
                    value_1156 = local_t2p_l69039_7112cc4e45_1135
                    value_1157 = _storage._copy_722c8d56560652(value_1156, False)
                    _stmt_stack[-1].append(value_1157)
                    value_1158 = _Cell(value_1157)
                    _stmt_stack[-1].append(value_1158)
                    value_1159 = local_t2p_l69040_90928b3cff_1143
                    value_1160 = _storage._copy_722c8d56560652(value_1159, False)
                    _stmt_stack[-1].append(value_1160)
                    value_1161 = _Cell(value_1160)
                    _stmt_stack[-1].append(value_1161)
                    with _roots.heap.scope_context:
                        try:
                            value_1162 = "react.lazy"
                            value_1163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1162,))
                            value_1164 = _Cell(value_1163)
                            value_1165 = _Vector([value_1164], 1)
                            local_t2p_l69042_3a88e39da8_1165 = _roots.bind(_Cell(value_1165))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1167 = _roots.keep(local_t2p_l69042_3a88e39da8_1165)
                        value_1168 = value_1167
                    value_1169 = _Cell(value_1168)
                    _stmt_stack[-1].append(value_1169)
                    value_1170 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_1155, value_1158, value_1161, value_1169)
                    _stmt_stack[-1].append(value_1170)
                    value_1171 = value_1170
                value_1172 = _Cell(value_1171)
                _stmt_stack[-1].append(value_1172)
                value_1173 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1132, value_1172)
            except (_Return, _Thrown) as _stmt_error:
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
                value_1174 = local_t2p_l68985_2056bd34a1_262
                value_1175 = _Cell(value_1174)
                _stmt_stack[-1].append(value_1175)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1176 = _Cell("Symbol")
                        _stmt_stack[-1].append(value_1176)
                        value_1177 = _Cell(True)
                        _stmt_stack[-1].append(value_1177)
                        value_1178 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_1176, value_1177)
                        _stmt_stack[-1].append(value_1178)
                        local_t2p_l69043_1593eee5b4_1178 = value_1178
                        _roots.scopes[-1].append(local_t2p_l69043_1593eee5b4_1178)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1180 = local_t2p_l69043_1593eee5b4_1178
                        value_1181 = _storage._copy_722c8d56560652(value_1180, False)
                        _stmt_stack[-1].append(value_1181)
                        value_1182 = _Cell(value_1181)
                        _stmt_stack[-1].append(value_1182)
                        value_1183 = "for"
                        value_1184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1183,))
                        _stmt_stack[-1].append(value_1184)
                        value_1185 = _Cell(value_1184)
                        _stmt_stack[-1].append(value_1185)
                        value_1186 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_1182, value_1185)
                        _stmt_stack[-1].append(value_1186)
                        local_t2p_l69044_3924317536_1186 = value_1186
                        _roots.scopes[-1].append(local_t2p_l69044_3924317536_1186)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1188 = local_t2p_l69043_1593eee5b4_1178
                        value_1189 = _storage._copy_722c8d56560652(value_1188, False)
                        _stmt_stack[-1].append(value_1189)
                        value_1190 = _Cell(value_1189)
                        _stmt_stack[-1].append(value_1190)
                        value_1191 = local_t2p_l69044_3924317536_1186
                        value_1192 = _storage._copy_722c8d56560652(value_1191, False)
                        _stmt_stack[-1].append(value_1192)
                        value_1193 = _Cell(value_1192)
                        _stmt_stack[-1].append(value_1193)
                        value_1194 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_1190, value_1193)
                        _stmt_stack[-1].append(value_1194)
                        local_t2p_l69045_0568e76d7a_1194 = value_1194
                        _roots.scopes[-1].append(local_t2p_l69045_0568e76d7a_1194)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1196 = local_t2p_l69045_0568e76d7a_1194
                    value_1197 = _storage._copy_722c8d56560652(value_1196, False)
                    _stmt_stack[-1].append(value_1197)
                    value_1198 = _Cell(value_1197)
                    _stmt_stack[-1].append(value_1198)
                    value_1199 = local_t2p_l69043_1593eee5b4_1178
                    value_1200 = _storage._copy_722c8d56560652(value_1199, False)
                    _stmt_stack[-1].append(value_1200)
                    value_1201 = _Cell(value_1200)
                    _stmt_stack[-1].append(value_1201)
                    value_1202 = local_t2p_l69044_3924317536_1186
                    value_1203 = _storage._copy_722c8d56560652(value_1202, False)
                    _stmt_stack[-1].append(value_1203)
                    value_1204 = _Cell(value_1203)
                    _stmt_stack[-1].append(value_1204)
                    with _roots.heap.scope_context:
                        try:
                            value_1205 = "react.activity"
                            value_1206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1205,))
                            value_1207 = _Cell(value_1206)
                            value_1208 = _Vector([value_1207], 1)
                            local_t2p_l69046_424548b000_1208 = _roots.bind(_Cell(value_1208))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1210 = _roots.keep(local_t2p_l69046_424548b000_1208)
                        value_1211 = value_1210
                    value_1212 = _Cell(value_1211)
                    _stmt_stack[-1].append(value_1212)
                    value_1213 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_1198, value_1201, value_1204, value_1212)
                    _stmt_stack[-1].append(value_1213)
                    value_1214 = value_1213
                value_1215 = _Cell(value_1214)
                _stmt_stack[-1].append(value_1215)
                value_1216 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1175, value_1215)
            except (_Return, _Thrown) as _stmt_error:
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
                value_1217 = local_t2p_l68986_f2ec914ba4_271
                value_1218 = _Cell(value_1217)
                _stmt_stack[-1].append(value_1218)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1219 = _Cell("Symbol")
                        _stmt_stack[-1].append(value_1219)
                        value_1220 = _Cell(True)
                        _stmt_stack[-1].append(value_1220)
                        value_1221 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_1219, value_1220)
                        _stmt_stack[-1].append(value_1221)
                        local_t2p_l69047_ae1d26f816_1221 = value_1221
                        _roots.scopes[-1].append(local_t2p_l69047_ae1d26f816_1221)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1223 = local_t2p_l69047_ae1d26f816_1221
                        value_1224 = _storage._copy_722c8d56560652(value_1223, False)
                        _stmt_stack[-1].append(value_1224)
                        value_1225 = _Cell(value_1224)
                        _stmt_stack[-1].append(value_1225)
                        value_1226 = "for"
                        value_1227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1226,))
                        _stmt_stack[-1].append(value_1227)
                        value_1228 = _Cell(value_1227)
                        _stmt_stack[-1].append(value_1228)
                        value_1229 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_1225, value_1228)
                        _stmt_stack[-1].append(value_1229)
                        local_t2p_l69048_0a30ff2263_1229 = value_1229
                        _roots.scopes[-1].append(local_t2p_l69048_0a30ff2263_1229)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1231 = local_t2p_l69047_ae1d26f816_1221
                        value_1232 = _storage._copy_722c8d56560652(value_1231, False)
                        _stmt_stack[-1].append(value_1232)
                        value_1233 = _Cell(value_1232)
                        _stmt_stack[-1].append(value_1233)
                        value_1234 = local_t2p_l69048_0a30ff2263_1229
                        value_1235 = _storage._copy_722c8d56560652(value_1234, False)
                        _stmt_stack[-1].append(value_1235)
                        value_1236 = _Cell(value_1235)
                        _stmt_stack[-1].append(value_1236)
                        value_1237 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_1233, value_1236)
                        _stmt_stack[-1].append(value_1237)
                        local_t2p_l69049_b97a9af774_1237 = value_1237
                        _roots.scopes[-1].append(local_t2p_l69049_b97a9af774_1237)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1239 = local_t2p_l69049_b97a9af774_1237
                    value_1240 = _storage._copy_722c8d56560652(value_1239, False)
                    _stmt_stack[-1].append(value_1240)
                    value_1241 = _Cell(value_1240)
                    _stmt_stack[-1].append(value_1241)
                    value_1242 = local_t2p_l69047_ae1d26f816_1221
                    value_1243 = _storage._copy_722c8d56560652(value_1242, False)
                    _stmt_stack[-1].append(value_1243)
                    value_1244 = _Cell(value_1243)
                    _stmt_stack[-1].append(value_1244)
                    value_1245 = local_t2p_l69048_0a30ff2263_1229
                    value_1246 = _storage._copy_722c8d56560652(value_1245, False)
                    _stmt_stack[-1].append(value_1246)
                    value_1247 = _Cell(value_1246)
                    _stmt_stack[-1].append(value_1247)
                    with _roots.heap.scope_context:
                        try:
                            value_1248 = "react.view_transition"
                            value_1249 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1248,))
                            value_1250 = _Cell(value_1249)
                            value_1251 = _Vector([value_1250], 1)
                            local_t2p_l69050_60db88ae93_1251 = _roots.bind(_Cell(value_1251))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1253 = _roots.keep(local_t2p_l69050_60db88ae93_1251)
                        value_1254 = value_1253
                    value_1255 = _Cell(value_1254)
                    _stmt_stack[-1].append(value_1255)
                    value_1256 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_1241, value_1244, value_1247, value_1255)
                    _stmt_stack[-1].append(value_1256)
                    value_1257 = value_1256
                value_1258 = _Cell(value_1257)
                _stmt_stack[-1].append(value_1258)
                value_1259 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1218, value_1258)
            except (_Return, _Thrown) as _stmt_error:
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
                value_1260 = local_t2p_l68987_4712fad0cc_280
                value_1261 = _Cell(value_1260)
                _stmt_stack[-1].append(value_1261)
                value_1262 = _Cell("Symbol")
                _stmt_stack[-1].append(value_1262)
                value_1263 = _Cell(True)
                _stmt_stack[-1].append(value_1263)
                value_1264 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_1262, value_1263)
                _stmt_stack[-1].append(value_1264)
                value_1265 = _Cell(value_1264)
                _stmt_stack[-1].append(value_1265)
                value_1266 = _Cell("iterator")
                _stmt_stack[-1].append(value_1266)
                value_1267 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1265, value_1266)
                _stmt_stack[-1].append(value_1267)
                value_1268 = _Cell(value_1267)
                _stmt_stack[-1].append(value_1268)
                value_1269 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1261, value_1268)
            except (_Return, _Thrown) as _stmt_error:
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
                value_1270 = local_t2p_l68988_3a617419cb_289
                value_1271 = _Cell(value_1270)
                _stmt_stack[-1].append(value_1271)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1272 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        _stmt_stack[-1].append(value_1272)
                        local_t2p_l69051_6ea82cdc11_1272 = value_1272
                        _roots.scopes[-1].append(local_t2p_l69051_6ea82cdc11_1272)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1274 = local_t2p_l69051_6ea82cdc11_1272
                        value_1275 = _storage._copy_722c8d56560652(value_1274, False)
                        _stmt_stack[-1].append(value_1275)
                        value_1276 = _Cell(value_1275)
                        _stmt_stack[-1].append(value_1276)
                        value_1277 = _Cell("isMounted")
                        _stmt_stack[-1].append(value_1277)
                        value_1278 = _Cell("isMounted")
                        _stmt_stack[-1].append(value_1278)
                        value_1279 = _Cell(0.0)
                        _stmt_stack[-1].append(value_1279)
                        value_1280 = _Cell("")
                        _stmt_stack[-1].append(value_1280)
                        value_1281 = _Cell(True)
                        _stmt_stack[-1].append(value_1281)
                        value_1282 = _Cell(True)
                        _stmt_stack[-1].append(value_1282)
                        def value_1283():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_b09022755016.fn____npm_cache_packages_40d85676dee7ae0556_ddf3396486(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_1283()
                            return _Function(unit_b09022755016.fn____npm_cache_packages_40d85676dee7ae0556_ddf3396486, invoke, clone, state._function_code(unit_b09022755016.fn____npm_cache_packages_40d85676dee7ae0556_ddf3396486), (state, ))
                        value_1284 = _roots.keep(value_1283())
                        value_1285 = _Cell(value_1284)
                        _stmt_stack[-1].append(value_1285)
                        value_1286 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_1278, value_1279, value_1280, value_1281, value_1282, value_1285)
                        _stmt_stack[-1].append(value_1286)
                        value_1287 = _Cell(value_1286)
                        _stmt_stack[-1].append(value_1287)
                        value_1288 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_1276, value_1277, value_1287)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1289 = local_t2p_l69051_6ea82cdc11_1272
                        value_1290 = _storage._copy_722c8d56560652(value_1289, False)
                        _stmt_stack[-1].append(value_1290)
                        value_1291 = _Cell(value_1290)
                        _stmt_stack[-1].append(value_1291)
                        value_1292 = _Cell("enqueueForceUpdate")
                        _stmt_stack[-1].append(value_1292)
                        value_1293 = _Cell("enqueueForceUpdate")
                        _stmt_stack[-1].append(value_1293)
                        value_1294 = _Cell(0.0)
                        _stmt_stack[-1].append(value_1294)
                        value_1295 = _Cell("")
                        _stmt_stack[-1].append(value_1295)
                        value_1296 = _Cell(True)
                        _stmt_stack[-1].append(value_1296)
                        value_1297 = _Cell(True)
                        _stmt_stack[-1].append(value_1297)
                        def value_1298():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_1dc316610b36.fn____npm_cache_packages_40d85676dee7ae0556_85949e256b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_1298()
                            return _Function(unit_1dc316610b36.fn____npm_cache_packages_40d85676dee7ae0556_85949e256b, invoke, clone, state._function_code(unit_1dc316610b36.fn____npm_cache_packages_40d85676dee7ae0556_85949e256b), (state, ))
                        value_1299 = _roots.keep(value_1298())
                        value_1300 = _Cell(value_1299)
                        _stmt_stack[-1].append(value_1300)
                        value_1301 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_1293, value_1294, value_1295, value_1296, value_1297, value_1300)
                        _stmt_stack[-1].append(value_1301)
                        value_1302 = _Cell(value_1301)
                        _stmt_stack[-1].append(value_1302)
                        value_1303 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_1291, value_1292, value_1302)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1304 = local_t2p_l69051_6ea82cdc11_1272
                        value_1305 = _storage._copy_722c8d56560652(value_1304, False)
                        _stmt_stack[-1].append(value_1305)
                        value_1306 = _Cell(value_1305)
                        _stmt_stack[-1].append(value_1306)
                        value_1307 = _Cell("enqueueReplaceState")
                        _stmt_stack[-1].append(value_1307)
                        value_1308 = _Cell("enqueueReplaceState")
                        _stmt_stack[-1].append(value_1308)
                        value_1309 = _Cell(0.0)
                        _stmt_stack[-1].append(value_1309)
                        value_1310 = _Cell("")
                        _stmt_stack[-1].append(value_1310)
                        value_1311 = _Cell(True)
                        _stmt_stack[-1].append(value_1311)
                        value_1312 = _Cell(True)
                        _stmt_stack[-1].append(value_1312)
                        def value_1313():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_737c6804da56.fn____npm_cache_packages_40d85676dee7ae0556_76f3a8ced0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_1313()
                            return _Function(unit_737c6804da56.fn____npm_cache_packages_40d85676dee7ae0556_76f3a8ced0, invoke, clone, state._function_code(unit_737c6804da56.fn____npm_cache_packages_40d85676dee7ae0556_76f3a8ced0), (state, ))
                        value_1314 = _roots.keep(value_1313())
                        value_1315 = _Cell(value_1314)
                        _stmt_stack[-1].append(value_1315)
                        value_1316 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_1308, value_1309, value_1310, value_1311, value_1312, value_1315)
                        _stmt_stack[-1].append(value_1316)
                        value_1317 = _Cell(value_1316)
                        _stmt_stack[-1].append(value_1317)
                        value_1318 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_1306, value_1307, value_1317)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1319 = local_t2p_l69051_6ea82cdc11_1272
                        value_1320 = _storage._copy_722c8d56560652(value_1319, False)
                        _stmt_stack[-1].append(value_1320)
                        value_1321 = _Cell(value_1320)
                        _stmt_stack[-1].append(value_1321)
                        value_1322 = _Cell("enqueueSetState")
                        _stmt_stack[-1].append(value_1322)
                        value_1323 = _Cell("enqueueSetState")
                        _stmt_stack[-1].append(value_1323)
                        value_1324 = _Cell(0.0)
                        _stmt_stack[-1].append(value_1324)
                        value_1325 = _Cell("")
                        _stmt_stack[-1].append(value_1325)
                        value_1326 = _Cell(True)
                        _stmt_stack[-1].append(value_1326)
                        value_1327 = _Cell(True)
                        _stmt_stack[-1].append(value_1327)
                        def value_1328():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_1f9095525dce.fn____npm_cache_packages_40d85676dee7ae0556_c27bb3c029(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_1328()
                            return _Function(unit_1f9095525dce.fn____npm_cache_packages_40d85676dee7ae0556_c27bb3c029, invoke, clone, state._function_code(unit_1f9095525dce.fn____npm_cache_packages_40d85676dee7ae0556_c27bb3c029), (state, ))
                        value_1329 = _roots.keep(value_1328())
                        value_1330 = _Cell(value_1329)
                        _stmt_stack[-1].append(value_1330)
                        value_1331 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_1323, value_1324, value_1325, value_1326, value_1327, value_1330)
                        _stmt_stack[-1].append(value_1331)
                        value_1332 = _Cell(value_1331)
                        _stmt_stack[-1].append(value_1332)
                        value_1333 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_1321, value_1322, value_1332)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1334 = local_t2p_l69051_6ea82cdc11_1272
                    value_1335 = _storage._copy_722c8d56560652(value_1334, False)
                    _stmt_stack[-1].append(value_1335)
                    value_1336 = value_1335
                value_1337 = _Cell(value_1336)
                _stmt_stack[-1].append(value_1337)
                value_1338 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1271, value_1337)
            except (_Return, _Thrown) as _stmt_error:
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
                value_1339 = local_t2p_l68989_d663adc8cb_298
                value_1340 = _Cell(value_1339)
                _stmt_stack[-1].append(value_1340)
                value_1341 = _Cell("Object")
                _stmt_stack[-1].append(value_1341)
                value_1342 = _Cell(True)
                _stmt_stack[-1].append(value_1342)
                value_1343 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_1341, value_1342)
                _stmt_stack[-1].append(value_1343)
                value_1344 = _Cell(value_1343)
                _stmt_stack[-1].append(value_1344)
                value_1345 = _Cell("assign")
                _stmt_stack[-1].append(value_1345)
                value_1346 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1344, value_1345)
                _stmt_stack[-1].append(value_1346)
                value_1347 = _Cell(value_1346)
                _stmt_stack[-1].append(value_1347)
                value_1348 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1340, value_1347)
            except (_Return, _Thrown) as _stmt_error:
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
                value_1349 = local_t2p_l68990_7303952773_307
                value_1350 = _Cell(value_1349)
                _stmt_stack[-1].append(value_1350)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1351 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        _stmt_stack[-1].append(value_1351)
                        local_t2p_l69052_6b4a84470a_1351 = value_1351
                        _roots.scopes[-1].append(local_t2p_l69052_6b4a84470a_1351)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1353 = local_t2p_l69052_6b4a84470a_1351
                    value_1354 = _storage._copy_722c8d56560652(value_1353, False)
                    _stmt_stack[-1].append(value_1354)
                    value_1355 = value_1354
                value_1356 = _Cell(value_1355)
                _stmt_stack[-1].append(value_1356)
                value_1357 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1350, value_1356)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_1358 = local_t2p_l68959_983bbcb446_28
                        value_1359 = _Cell(value_1358)
                        _stmt_stack[-1].append(value_1359)
                        value_1360 = _Cell("Component")
                        _stmt_stack[-1].append(value_1360)
                        value_1361 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1359, value_1360)
                        _stmt_stack[-1].append(value_1361)
                        value_1362 = _Cell(value_1361)
                        _stmt_stack[-1].append(value_1362)
                        value_1363 = _Cell("prototype")
                        _stmt_stack[-1].append(value_1363)
                        value_1364 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1362, value_1363)
                        _stmt_stack[-1].append(value_1364)
                        local_t2p_l69053_c48b4bd770_1364 = value_1364
                        _roots.scopes[-1].append(local_t2p_l69053_c48b4bd770_1364)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1366 = "isReactComponent"
                        value_1367 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1366,))
                        local_t2p_l69054_12a85696f6_1367 = value_1367
                        _roots.scopes[-1].append(local_t2p_l69054_12a85696f6_1367)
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
                                    value_1369 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                    _stmt_stack[-1].append(value_1369)
                                    local_t2p_l69055_e7bb50ddc5_1369 = value_1369
                                    _roots.scopes[-1].append(local_t2p_l69055_e7bb50ddc5_1369)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1371 = local_t2p_l69055_e7bb50ddc5_1369
                                value_1372 = _storage._copy_722c8d56560652(value_1371, False)
                                _stmt_stack[-1].append(value_1372)
                                value_1373 = value_1372
                            local_t2p_l69056_adaa1abf41_1373 = value_1373
                            _roots.scopes[-1].append(local_t2p_l69056_adaa1abf41_1373)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_1375 = local_t2p_l69053_c48b4bd770_1364
                            value_1376 = _storage._copy_722c8d56560652(value_1375, False)
                            _stmt_stack[-1].append(value_1376)
                            value_1377 = _Cell(value_1376)
                            _stmt_stack[-1].append(value_1377)
                            value_1378 = local_t2p_l69054_12a85696f6_1367
                            value_1379 = _storage._copy_722c8d56560652(value_1378, False)
                            _stmt_stack[-1].append(value_1379)
                            value_1380 = _Cell(value_1379)
                            _stmt_stack[-1].append(value_1380)
                            value_1381 = local_t2p_l69056_adaa1abf41_1373
                            value_1382 = _storage._copy_722c8d56560652(value_1381, False)
                            _stmt_stack[-1].append(value_1382)
                            value_1383 = _Cell(value_1382)
                            _stmt_stack[-1].append(value_1383)
                            value_1384 = _Cell(True)
                            _stmt_stack[-1].append(value_1384)
                            value_1385 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1377, value_1380, value_1383, value_1384)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1386 = local_t2p_l69056_adaa1abf41_1373
                        value_1387 = _storage._copy_722c8d56560652(value_1386, False)
                        _stmt_stack[-1].append(value_1387)
                        value_1388 = value_1387
                    value_1389 = _roots.keep(value_1388)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_1390 = local_t2p_l68959_983bbcb446_28
                        value_1391 = _Cell(value_1390)
                        _stmt_stack[-1].append(value_1391)
                        value_1392 = _Cell("Component")
                        _stmt_stack[-1].append(value_1392)
                        value_1393 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1391, value_1392)
                        _stmt_stack[-1].append(value_1393)
                        value_1394 = _Cell(value_1393)
                        _stmt_stack[-1].append(value_1394)
                        value_1395 = _Cell("prototype")
                        _stmt_stack[-1].append(value_1395)
                        value_1396 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1394, value_1395)
                        _stmt_stack[-1].append(value_1396)
                        local_t2p_l69057_5a750f1d6e_1396 = value_1396
                        _roots.scopes[-1].append(local_t2p_l69057_5a750f1d6e_1396)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1398 = "setState"
                        value_1399 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1398,))
                        local_t2p_l69058_0faf976757_1399 = value_1399
                        _roots.scopes[-1].append(local_t2p_l69058_0faf976757_1399)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1401 = _Cell("")
                            _stmt_stack[-1].append(value_1401)
                            value_1402 = _Cell(2.0)
                            _stmt_stack[-1].append(value_1402)
                            value_1403 = _Cell("")
                            _stmt_stack[-1].append(value_1403)
                            value_1404 = _Cell(True)
                            _stmt_stack[-1].append(value_1404)
                            value_1405 = _Cell(True)
                            _stmt_stack[-1].append(value_1405)
                            def value_1406():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_b09022755016.fn____npm_cache_packages_40d85676dee7ae0556_4821942b0b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_1406()
                                return _Function(unit_b09022755016.fn____npm_cache_packages_40d85676dee7ae0556_4821942b0b, invoke, clone, state._function_code(unit_b09022755016.fn____npm_cache_packages_40d85676dee7ae0556_4821942b0b), (state, ))
                            value_1407 = _roots.keep(value_1406())
                            value_1408 = _Cell(value_1407)
                            _stmt_stack[-1].append(value_1408)
                            value_1409 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_1401, value_1402, value_1403, value_1404, value_1405, value_1408)
                            _stmt_stack[-1].append(value_1409)
                            local_t2p_l69059_8648e92d90_1409 = value_1409
                            _roots.scopes[-1].append(local_t2p_l69059_8648e92d90_1409)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_1411 = local_t2p_l69057_5a750f1d6e_1396
                            value_1412 = _storage._copy_722c8d56560652(value_1411, False)
                            _stmt_stack[-1].append(value_1412)
                            value_1413 = _Cell(value_1412)
                            _stmt_stack[-1].append(value_1413)
                            value_1414 = local_t2p_l69058_0faf976757_1399
                            value_1415 = _storage._copy_722c8d56560652(value_1414, False)
                            _stmt_stack[-1].append(value_1415)
                            value_1416 = _Cell(value_1415)
                            _stmt_stack[-1].append(value_1416)
                            value_1417 = local_t2p_l69059_8648e92d90_1409
                            value_1418 = _storage._copy_722c8d56560652(value_1417, False)
                            _stmt_stack[-1].append(value_1418)
                            value_1419 = _Cell(value_1418)
                            _stmt_stack[-1].append(value_1419)
                            value_1420 = _Cell(True)
                            _stmt_stack[-1].append(value_1420)
                            value_1421 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1413, value_1416, value_1419, value_1420)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1422 = local_t2p_l69059_8648e92d90_1409
                        value_1423 = _storage._copy_722c8d56560652(value_1422, False)
                        _stmt_stack[-1].append(value_1423)
                        value_1424 = value_1423
                    value_1425 = _roots.keep(value_1424)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_1426 = local_t2p_l68959_983bbcb446_28
                        value_1427 = _Cell(value_1426)
                        _stmt_stack[-1].append(value_1427)
                        value_1428 = _Cell("Component")
                        _stmt_stack[-1].append(value_1428)
                        value_1429 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1427, value_1428)
                        _stmt_stack[-1].append(value_1429)
                        value_1430 = _Cell(value_1429)
                        _stmt_stack[-1].append(value_1430)
                        value_1431 = _Cell("prototype")
                        _stmt_stack[-1].append(value_1431)
                        value_1432 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1430, value_1431)
                        _stmt_stack[-1].append(value_1432)
                        local_t2p_l69060_35dd0996fc_1432 = value_1432
                        _roots.scopes[-1].append(local_t2p_l69060_35dd0996fc_1432)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1434 = "forceUpdate"
                        value_1435 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1434,))
                        local_t2p_l69061_9a9b462702_1435 = value_1435
                        _roots.scopes[-1].append(local_t2p_l69061_9a9b462702_1435)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1437 = _Cell("")
                            _stmt_stack[-1].append(value_1437)
                            value_1438 = _Cell(1.0)
                            _stmt_stack[-1].append(value_1438)
                            value_1439 = _Cell("")
                            _stmt_stack[-1].append(value_1439)
                            value_1440 = _Cell(True)
                            _stmt_stack[-1].append(value_1440)
                            value_1441 = _Cell(True)
                            _stmt_stack[-1].append(value_1441)
                            def value_1442():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_11d356512a4f.fn____npm_cache_packages_40d85676dee7ae0556_f0c6f66357(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_1442()
                                return _Function(unit_11d356512a4f.fn____npm_cache_packages_40d85676dee7ae0556_f0c6f66357, invoke, clone, state._function_code(unit_11d356512a4f.fn____npm_cache_packages_40d85676dee7ae0556_f0c6f66357), (state, ))
                            value_1443 = _roots.keep(value_1442())
                            value_1444 = _Cell(value_1443)
                            _stmt_stack[-1].append(value_1444)
                            value_1445 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_1437, value_1438, value_1439, value_1440, value_1441, value_1444)
                            _stmt_stack[-1].append(value_1445)
                            local_t2p_l69062_030e8cbf48_1445 = value_1445
                            _roots.scopes[-1].append(local_t2p_l69062_030e8cbf48_1445)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_1447 = local_t2p_l69060_35dd0996fc_1432
                            value_1448 = _storage._copy_722c8d56560652(value_1447, False)
                            _stmt_stack[-1].append(value_1448)
                            value_1449 = _Cell(value_1448)
                            _stmt_stack[-1].append(value_1449)
                            value_1450 = local_t2p_l69061_9a9b462702_1435
                            value_1451 = _storage._copy_722c8d56560652(value_1450, False)
                            _stmt_stack[-1].append(value_1451)
                            value_1452 = _Cell(value_1451)
                            _stmt_stack[-1].append(value_1452)
                            value_1453 = local_t2p_l69062_030e8cbf48_1445
                            value_1454 = _storage._copy_722c8d56560652(value_1453, False)
                            _stmt_stack[-1].append(value_1454)
                            value_1455 = _Cell(value_1454)
                            _stmt_stack[-1].append(value_1455)
                            value_1456 = _Cell(True)
                            _stmt_stack[-1].append(value_1456)
                            value_1457 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1449, value_1452, value_1455, value_1456)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1458 = local_t2p_l69062_030e8cbf48_1445
                        value_1459 = _storage._copy_722c8d56560652(value_1458, False)
                        _stmt_stack[-1].append(value_1459)
                        value_1460 = value_1459
                    value_1461 = _roots.keep(value_1460)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_1462 = local_t2p_l68960_5e8c41edcc_37
                        value_1463 = _Cell(value_1462)
                        _stmt_stack[-1].append(value_1463)
                        value_1464 = _Cell("ComponentDummy")
                        _stmt_stack[-1].append(value_1464)
                        value_1465 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1463, value_1464)
                        _stmt_stack[-1].append(value_1465)
                        local_t2p_l69063_34bdce2551_1465 = value_1465
                        _roots.scopes[-1].append(local_t2p_l69063_34bdce2551_1465)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1467 = "prototype"
                        value_1468 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1467,))
                        local_t2p_l69064_e339a14976_1468 = value_1468
                        _roots.scopes[-1].append(local_t2p_l69064_e339a14976_1468)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1470 = local_t2p_l68959_983bbcb446_28
                            value_1471 = _Cell(value_1470)
                            _stmt_stack[-1].append(value_1471)
                            value_1472 = _Cell("Component")
                            _stmt_stack[-1].append(value_1472)
                            value_1473 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1471, value_1472)
                            _stmt_stack[-1].append(value_1473)
                            value_1474 = _Cell(value_1473)
                            _stmt_stack[-1].append(value_1474)
                            value_1475 = _Cell("prototype")
                            _stmt_stack[-1].append(value_1475)
                            value_1476 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1474, value_1475)
                            _stmt_stack[-1].append(value_1476)
                            local_t2p_l69065_a92c8152e6_1476 = value_1476
                            _roots.scopes[-1].append(local_t2p_l69065_a92c8152e6_1476)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_1478 = local_t2p_l69063_34bdce2551_1465
                            value_1479 = _storage._copy_722c8d56560652(value_1478, False)
                            _stmt_stack[-1].append(value_1479)
                            value_1480 = _Cell(value_1479)
                            _stmt_stack[-1].append(value_1480)
                            value_1481 = local_t2p_l69064_e339a14976_1468
                            value_1482 = _storage._copy_722c8d56560652(value_1481, False)
                            _stmt_stack[-1].append(value_1482)
                            value_1483 = _Cell(value_1482)
                            _stmt_stack[-1].append(value_1483)
                            value_1484 = local_t2p_l69065_a92c8152e6_1476
                            value_1485 = _storage._copy_722c8d56560652(value_1484, False)
                            _stmt_stack[-1].append(value_1485)
                            value_1486 = _Cell(value_1485)
                            _stmt_stack[-1].append(value_1486)
                            value_1487 = _Cell(True)
                            _stmt_stack[-1].append(value_1487)
                            value_1488 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1480, value_1483, value_1486, value_1487)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1489 = local_t2p_l69065_a92c8152e6_1476
                        value_1490 = _storage._copy_722c8d56560652(value_1489, False)
                        _stmt_stack[-1].append(value_1490)
                        value_1491 = value_1490
                    value_1492 = _roots.keep(value_1491)
            except (_Return, _Thrown) as _stmt_error:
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
                value_1493 = local_t2p_l68991_1f1839f2c1_316
                value_1494 = _Cell(value_1493)
                _stmt_stack[-1].append(value_1494)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1495 = local_t2p_l68961_682fe7b49c_46
                        value_1496 = _Cell(value_1495)
                        _stmt_stack[-1].append(value_1496)
                        value_1497 = _Cell("PureComponent")
                        _stmt_stack[-1].append(value_1497)
                        value_1498 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1496, value_1497)
                        _stmt_stack[-1].append(value_1498)
                        local_t2p_l69066_fb09acb0bf_1498 = value_1498
                        _roots.scopes[-1].append(local_t2p_l69066_fb09acb0bf_1498)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1500 = "prototype"
                        value_1501 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1500,))
                        local_t2p_l69067_d8a6e50280_1501 = value_1501
                        _roots.scopes[-1].append(local_t2p_l69067_d8a6e50280_1501)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1503 = local_t2p_l68960_5e8c41edcc_37
                            value_1504 = _Cell(value_1503)
                            _stmt_stack[-1].append(value_1504)
                            value_1505 = _Cell("ComponentDummy")
                            _stmt_stack[-1].append(value_1505)
                            value_1506 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1504, value_1505)
                            _stmt_stack[-1].append(value_1506)
                            value_1507 = _Cell(value_1506)
                            _stmt_stack[-1].append(value_1507)
                            with _roots.heap.scope_context:
                                try:
                                    value_1508 = _Vector([], 0)
                                    local_t2p_l69068_d0828cc4a0_1508 = _roots.bind(_Cell(value_1508))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1510 = _roots.keep(local_t2p_l69068_d0828cc4a0_1508)
                                value_1511 = value_1510
                            value_1512 = _Cell(value_1511)
                            _stmt_stack[-1].append(value_1512)
                            value_1513 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_1507, value_1512)
                            _stmt_stack[-1].append(value_1513)
                            local_t2p_l69069_9bacd55ea2_1513 = value_1513
                            _roots.scopes[-1].append(local_t2p_l69069_9bacd55ea2_1513)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_1515 = local_t2p_l69066_fb09acb0bf_1498
                            value_1516 = _storage._copy_722c8d56560652(value_1515, False)
                            _stmt_stack[-1].append(value_1516)
                            value_1517 = _Cell(value_1516)
                            _stmt_stack[-1].append(value_1517)
                            value_1518 = local_t2p_l69067_d8a6e50280_1501
                            value_1519 = _storage._copy_722c8d56560652(value_1518, False)
                            _stmt_stack[-1].append(value_1519)
                            value_1520 = _Cell(value_1519)
                            _stmt_stack[-1].append(value_1520)
                            value_1521 = local_t2p_l69069_9bacd55ea2_1513
                            value_1522 = _storage._copy_722c8d56560652(value_1521, False)
                            _stmt_stack[-1].append(value_1522)
                            value_1523 = _Cell(value_1522)
                            _stmt_stack[-1].append(value_1523)
                            value_1524 = _Cell(True)
                            _stmt_stack[-1].append(value_1524)
                            value_1525 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1517, value_1520, value_1523, value_1524)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1526 = local_t2p_l69069_9bacd55ea2_1513
                        value_1527 = _storage._copy_722c8d56560652(value_1526, False)
                        _stmt_stack[-1].append(value_1527)
                        value_1528 = value_1527
                    value_1529 = _roots.keep(value_1528)
                value_1530 = _Cell(value_1529)
                _stmt_stack[-1].append(value_1530)
                value_1531 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1494, value_1530)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_1532 = local_t2p_l68991_1f1839f2c1_316
                        value_1533 = _Cell(value_1532)
                        _stmt_stack[-1].append(value_1533)
                        value_1534 = _Cell("pureComponentPrototype")
                        _stmt_stack[-1].append(value_1534)
                        value_1535 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1533, value_1534)
                        _stmt_stack[-1].append(value_1535)
                        local_t2p_l69070_0ed76910c3_1535 = value_1535
                        _roots.scopes[-1].append(local_t2p_l69070_0ed76910c3_1535)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1537 = "constructor"
                        value_1538 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1537,))
                        local_t2p_l69071_802d282a09_1538 = value_1538
                        _roots.scopes[-1].append(local_t2p_l69071_802d282a09_1538)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1540 = local_t2p_l68961_682fe7b49c_46
                            value_1541 = _Cell(value_1540)
                            _stmt_stack[-1].append(value_1541)
                            value_1542 = _Cell("PureComponent")
                            _stmt_stack[-1].append(value_1542)
                            value_1543 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1541, value_1542)
                            _stmt_stack[-1].append(value_1543)
                            local_t2p_l69072_66cbf88824_1543 = value_1543
                            _roots.scopes[-1].append(local_t2p_l69072_66cbf88824_1543)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_1545 = local_t2p_l69070_0ed76910c3_1535
                            value_1546 = _storage._copy_722c8d56560652(value_1545, False)
                            _stmt_stack[-1].append(value_1546)
                            value_1547 = _Cell(value_1546)
                            _stmt_stack[-1].append(value_1547)
                            value_1548 = local_t2p_l69071_802d282a09_1538
                            value_1549 = _storage._copy_722c8d56560652(value_1548, False)
                            _stmt_stack[-1].append(value_1549)
                            value_1550 = _Cell(value_1549)
                            _stmt_stack[-1].append(value_1550)
                            value_1551 = local_t2p_l69072_66cbf88824_1543
                            value_1552 = _storage._copy_722c8d56560652(value_1551, False)
                            _stmt_stack[-1].append(value_1552)
                            value_1553 = _Cell(value_1552)
                            _stmt_stack[-1].append(value_1553)
                            value_1554 = _Cell(True)
                            _stmt_stack[-1].append(value_1554)
                            value_1555 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1547, value_1550, value_1553, value_1554)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1556 = local_t2p_l69072_66cbf88824_1543
                        value_1557 = _storage._copy_722c8d56560652(value_1556, False)
                        _stmt_stack[-1].append(value_1557)
                        value_1558 = value_1557
                    value_1559 = _roots.keep(value_1558)
            except (_Return, _Thrown) as _stmt_error:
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
                value_1560 = local_t2p_l68989_d663adc8cb_298
                value_1561 = _Cell(value_1560)
                _stmt_stack[-1].append(value_1561)
                value_1562 = _Cell("assign")
                _stmt_stack[-1].append(value_1562)
                value_1563 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1561, value_1562)
                _stmt_stack[-1].append(value_1563)
                value_1564 = _Cell(value_1563)
                _stmt_stack[-1].append(value_1564)
                value_1565 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1565)
                value_1566 = _Cell(value_1565)
                _stmt_stack[-1].append(value_1566)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1567 = local_t2p_l68991_1f1839f2c1_316
                        value_1568 = _Cell(value_1567)
                        _stmt_stack[-1].append(value_1568)
                        value_1569 = _Cell("pureComponentPrototype")
                        _stmt_stack[-1].append(value_1569)
                        value_1570 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1568, value_1569)
                        _stmt_stack[-1].append(value_1570)
                        value_1571 = _Cell(value_1570)
                        _stmt_stack[-1].append(value_1571)
                        value_1572 = local_t2p_l68959_983bbcb446_28
                        value_1573 = _Cell(value_1572)
                        _stmt_stack[-1].append(value_1573)
                        value_1574 = _Cell("Component")
                        _stmt_stack[-1].append(value_1574)
                        value_1575 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1573, value_1574)
                        _stmt_stack[-1].append(value_1575)
                        value_1576 = _Cell(value_1575)
                        _stmt_stack[-1].append(value_1576)
                        value_1577 = _Cell("prototype")
                        _stmt_stack[-1].append(value_1577)
                        value_1578 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1576, value_1577)
                        _stmt_stack[-1].append(value_1578)
                        value_1579 = _Cell(value_1578)
                        _stmt_stack[-1].append(value_1579)
                        value_1580 = _roots.keep(_Vector([value_1571, value_1579], 2))
                        local_t2p_l69073_e9ae853f04_1580 = _roots.bind(_Cell(value_1580))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1582 = _roots.keep(local_t2p_l69073_e9ae853f04_1580)
                    value_1583 = value_1582
                value_1584 = _Cell(value_1583)
                _stmt_stack[-1].append(value_1584)
                value_1585 = _Cell("assign")
                _stmt_stack[-1].append(value_1585)
                value_1586 = _Cell(True)
                _stmt_stack[-1].append(value_1586)
                value_1587 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_1564, value_1566, value_1584, value_1585, value_1586)
                _stmt_stack[-1].append(value_1587)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_1588 = local_t2p_l68991_1f1839f2c1_316
                        value_1589 = _Cell(value_1588)
                        _stmt_stack[-1].append(value_1589)
                        value_1590 = _Cell("pureComponentPrototype")
                        _stmt_stack[-1].append(value_1590)
                        value_1591 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1589, value_1590)
                        _stmt_stack[-1].append(value_1591)
                        local_t2p_l69074_7efb691ba1_1591 = value_1591
                        _roots.scopes[-1].append(local_t2p_l69074_7efb691ba1_1591)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1593 = "isPureReactComponent"
                        value_1594 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1593,))
                        local_t2p_l69075_3b80fb584e_1594 = value_1594
                        _roots.scopes[-1].append(local_t2p_l69075_3b80fb584e_1594)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1596 = 0.0
                            value_1597 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1596,))
                            _stmt_stack[-1].append(value_1597)
                            value_1598 = _Cell(value_1597)
                            _stmt_stack[-1].append(value_1598)
                            value_1599 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1598)
                            value_1600 = not (value_1599)
                            value_1601 = value_1600
                            value_1602 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1601,))
                            _stmt_stack[-1].append(value_1602)
                            local_t2p_l69076_acd616d8af_1602 = value_1602
                            _roots.scopes[-1].append(local_t2p_l69076_acd616d8af_1602)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_1604 = local_t2p_l69074_7efb691ba1_1591
                            value_1605 = _storage._copy_722c8d56560652(value_1604, False)
                            _stmt_stack[-1].append(value_1605)
                            value_1606 = _Cell(value_1605)
                            _stmt_stack[-1].append(value_1606)
                            value_1607 = local_t2p_l69075_3b80fb584e_1594
                            value_1608 = _storage._copy_722c8d56560652(value_1607, False)
                            _stmt_stack[-1].append(value_1608)
                            value_1609 = _Cell(value_1608)
                            _stmt_stack[-1].append(value_1609)
                            value_1610 = local_t2p_l69076_acd616d8af_1602
                            value_1611 = _storage._copy_722c8d56560652(value_1610, False)
                            _stmt_stack[-1].append(value_1611)
                            value_1612 = _Cell(value_1611)
                            _stmt_stack[-1].append(value_1612)
                            value_1613 = _Cell(True)
                            _stmt_stack[-1].append(value_1613)
                            value_1614 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1606, value_1609, value_1612, value_1613)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1615 = local_t2p_l69076_acd616d8af_1602
                        value_1616 = _storage._copy_722c8d56560652(value_1615, False)
                        _stmt_stack[-1].append(value_1616)
                        value_1617 = value_1616
                    value_1618 = _roots.keep(value_1617)
            except (_Return, _Thrown) as _stmt_error:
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
                value_1619 = local_t2p_l68992_165449494c_325
                value_1620 = _Cell(value_1619)
                _stmt_stack[-1].append(value_1620)
                value_1621 = _Cell("Array")
                _stmt_stack[-1].append(value_1621)
                value_1622 = _Cell(True)
                _stmt_stack[-1].append(value_1622)
                value_1623 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_1621, value_1622)
                _stmt_stack[-1].append(value_1623)
                value_1624 = _Cell(value_1623)
                _stmt_stack[-1].append(value_1624)
                value_1625 = _Cell("isArray")
                _stmt_stack[-1].append(value_1625)
                value_1626 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1624, value_1625)
                _stmt_stack[-1].append(value_1626)
                value_1627 = _Cell(value_1626)
                _stmt_stack[-1].append(value_1627)
                value_1628 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1620, value_1627)
            except (_Return, _Thrown) as _stmt_error:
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
                value_1629 = local_t2p_l68993_7091bc5e89_334
                value_1630 = _Cell(value_1629)
                _stmt_stack[-1].append(value_1630)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1631 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        _stmt_stack[-1].append(value_1631)
                        local_t2p_l69077_ad241289d5_1631 = value_1631
                        _roots.scopes[-1].append(local_t2p_l69077_ad241289d5_1631)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1633 = local_t2p_l69077_ad241289d5_1631
                        value_1634 = _storage._copy_722c8d56560652(value_1633, False)
                        _stmt_stack[-1].append(value_1634)
                        value_1635 = _Cell(value_1634)
                        _stmt_stack[-1].append(value_1635)
                        value_1636 = _Cell("H")
                        _stmt_stack[-1].append(value_1636)
                        value_1637 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_1637)
                        value_1638 = _Cell(value_1637)
                        _stmt_stack[-1].append(value_1638)
                        value_1639 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_1635, value_1636, value_1638)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1640 = local_t2p_l69077_ad241289d5_1631
                        value_1641 = _storage._copy_722c8d56560652(value_1640, False)
                        _stmt_stack[-1].append(value_1641)
                        value_1642 = _Cell(value_1641)
                        _stmt_stack[-1].append(value_1642)
                        value_1643 = _Cell("A")
                        _stmt_stack[-1].append(value_1643)
                        value_1644 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_1644)
                        value_1645 = _Cell(value_1644)
                        _stmt_stack[-1].append(value_1645)
                        value_1646 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_1642, value_1643, value_1645)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1647 = local_t2p_l69077_ad241289d5_1631
                        value_1648 = _storage._copy_722c8d56560652(value_1647, False)
                        _stmt_stack[-1].append(value_1648)
                        value_1649 = _Cell(value_1648)
                        _stmt_stack[-1].append(value_1649)
                        value_1650 = _Cell("T")
                        _stmt_stack[-1].append(value_1650)
                        value_1651 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_1651)
                        value_1652 = _Cell(value_1651)
                        _stmt_stack[-1].append(value_1652)
                        value_1653 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_1649, value_1650, value_1652)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1654 = local_t2p_l69077_ad241289d5_1631
                        value_1655 = _storage._copy_722c8d56560652(value_1654, False)
                        _stmt_stack[-1].append(value_1655)
                        value_1656 = _Cell(value_1655)
                        _stmt_stack[-1].append(value_1656)
                        value_1657 = _Cell("S")
                        _stmt_stack[-1].append(value_1657)
                        value_1658 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_1658)
                        value_1659 = _Cell(value_1658)
                        _stmt_stack[-1].append(value_1659)
                        value_1660 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_1656, value_1657, value_1659)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1661 = local_t2p_l69077_ad241289d5_1631
                    value_1662 = _storage._copy_722c8d56560652(value_1661, False)
                    _stmt_stack[-1].append(value_1662)
                    value_1663 = value_1662
                value_1664 = _Cell(value_1663)
                _stmt_stack[-1].append(value_1664)
                value_1665 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1630, value_1664)
            except (_Return, _Thrown) as _stmt_error:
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
                value_1666 = local_t2p_l68994_6f50551048_343
                value_1667 = _Cell(value_1666)
                _stmt_stack[-1].append(value_1667)
                value_1668 = _Cell("Object")
                _stmt_stack[-1].append(value_1668)
                value_1669 = _Cell(True)
                _stmt_stack[-1].append(value_1669)
                value_1670 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_1668, value_1669)
                _stmt_stack[-1].append(value_1670)
                value_1671 = _Cell(value_1670)
                _stmt_stack[-1].append(value_1671)
                value_1672 = _Cell("prototype")
                _stmt_stack[-1].append(value_1672)
                value_1673 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1671, value_1672)
                _stmt_stack[-1].append(value_1673)
                value_1674 = _Cell(value_1673)
                _stmt_stack[-1].append(value_1674)
                value_1675 = _Cell("hasOwnProperty")
                _stmt_stack[-1].append(value_1675)
                value_1676 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1674, value_1675)
                _stmt_stack[-1].append(value_1676)
                value_1677 = _Cell(value_1676)
                _stmt_stack[-1].append(value_1677)
                value_1678 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1667, value_1677)
            except (_Return, _Thrown) as _stmt_error:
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
                value_1679 = local_t2p_l68995_68a653db93_352
                value_1680 = _Cell(value_1679)
                _stmt_stack[-1].append(value_1680)
                value_1681 = _Cell("/\\/+/g")
                _stmt_stack[-1].append(value_1681)
                value_1682 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, value_1681)
                _stmt_stack[-1].append(value_1682)
                value_1683 = _Cell(value_1682)
                _stmt_stack[-1].append(value_1683)
                value_1684 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1680, value_1683)
            except (_Return, _Thrown) as _stmt_error:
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
                value_1685 = local_t2p_l68996_b36e8fed27_361
                value_1686 = _Cell(value_1685)
                _stmt_stack[-1].append(value_1686)
                value_1687 = "function"
                value_1688 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1687,))
                _stmt_stack[-1].append(value_1688)
                value_1689 = _Cell(value_1688)
                _stmt_stack[-1].append(value_1689)
                value_1690 = _Cell("reportError")
                _stmt_stack[-1].append(value_1690)
                value_1691 = _Cell(True)
                _stmt_stack[-1].append(value_1691)
                value_1692 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__e49f88207d(state, value_1690, value_1691)
                value_1693 = value_1692
                value_1694 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1693,))
                _stmt_stack[-1].append(value_1694)
                value_1695 = _Cell(value_1694)
                _stmt_stack[-1].append(value_1695)
                value_1696 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_1689, value_1695)
                value_1697 = value_1696
                value_1698 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1697,))
                _stmt_stack[-1].append(value_1698)
                value_1699 = _Cell(value_1698)
                _stmt_stack[-1].append(value_1699)
                value_1700 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1699)
                if value_1700:
                    value_1702 = _Cell("reportError")
                    _stmt_stack[-1].append(value_1702)
                    value_1703 = _Cell(True)
                    _stmt_stack[-1].append(value_1703)
                    value_1704 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_1702, value_1703)
                    _stmt_stack[-1].append(value_1704)
                    value_1701 = value_1704
                else:
                    value_1705 = _Cell("")
                    _stmt_stack[-1].append(value_1705)
                    value_1706 = _Cell(1.0)
                    _stmt_stack[-1].append(value_1706)
                    value_1707 = _Cell("")
                    _stmt_stack[-1].append(value_1707)
                    value_1708 = _Cell(True)
                    _stmt_stack[-1].append(value_1708)
                    value_1709 = _Cell(True)
                    _stmt_stack[-1].append(value_1709)
                    def value_1710():
                        def invoke(argument0, argument1, argument2, argument3):
                            return unit_1034c6c2af5e.fn____npm_cache_packages_40d85676dee7ae0556_3836695578(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_1710()
                        return _Function(unit_1034c6c2af5e.fn____npm_cache_packages_40d85676dee7ae0556_3836695578, invoke, clone, state._function_code(unit_1034c6c2af5e.fn____npm_cache_packages_40d85676dee7ae0556_3836695578), (state, ))
                    value_1711 = _roots.keep(value_1710())
                    value_1712 = _Cell(value_1711)
                    _stmt_stack[-1].append(value_1712)
                    value_1713 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_1705, value_1706, value_1707, value_1708, value_1709, value_1712)
                    _stmt_stack[-1].append(value_1713)
                    value_1701 = value_1713
                value_1714 = _Cell(value_1701)
                _stmt_stack[-1].append(value_1714)
                value_1715 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1686, value_1714)
            except (_Return, _Thrown) as _stmt_error:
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
                value_1716 = local_t2p_l68997_bec3ca9dad_370
                value_1717 = _Cell(value_1716)
                _stmt_stack[-1].append(value_1717)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1718 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        _stmt_stack[-1].append(value_1718)
                        local_t2p_l69078_e093432247_1718 = value_1718
                        _roots.scopes[-1].append(local_t2p_l69078_e093432247_1718)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1720 = local_t2p_l69078_e093432247_1718
                        value_1721 = _storage._copy_722c8d56560652(value_1720, False)
                        _stmt_stack[-1].append(value_1721)
                        value_1722 = _Cell(value_1721)
                        _stmt_stack[-1].append(value_1722)
                        value_1723 = _Cell("map")
                        _stmt_stack[-1].append(value_1723)
                        value_1724 = local_t2p_l68970_e1787bbe3d_127
                        value_1725 = _Cell(value_1724)
                        _stmt_stack[-1].append(value_1725)
                        value_1726 = _Cell("mapChildren")
                        _stmt_stack[-1].append(value_1726)
                        value_1727 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1725, value_1726)
                        _stmt_stack[-1].append(value_1727)
                        value_1728 = _Cell(value_1727)
                        _stmt_stack[-1].append(value_1728)
                        value_1729 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_1722, value_1723, value_1728)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1730 = local_t2p_l69078_e093432247_1718
                        value_1731 = _storage._copy_722c8d56560652(value_1730, False)
                        _stmt_stack[-1].append(value_1731)
                        value_1732 = _Cell(value_1731)
                        _stmt_stack[-1].append(value_1732)
                        value_1733 = _Cell("forEach")
                        _stmt_stack[-1].append(value_1733)
                        value_1734 = _Cell("forEach")
                        _stmt_stack[-1].append(value_1734)
                        value_1735 = _Cell(3.0)
                        _stmt_stack[-1].append(value_1735)
                        value_1736 = _Cell("")
                        _stmt_stack[-1].append(value_1736)
                        value_1737 = _Cell(True)
                        _stmt_stack[-1].append(value_1737)
                        value_1738 = _Cell(True)
                        _stmt_stack[-1].append(value_1738)
                        value_1739 = local_t2p_l68970_e1787bbe3d_127
                        value_1740 = _Cell(value_1739)
                        _stmt_stack[-1].append(value_1740)
                        def value_1741(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return unit_cd40dbf1a1a1.fn____npm_cache_packages_40d85676dee7ae0556_ab652e5f03(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_1742 = capture0.get()
                                value_1743 = _Cell(value_1742)
                                return value_1741(value_1743)
                            return _Function(unit_cd40dbf1a1a1.fn____npm_cache_packages_40d85676dee7ae0556_ab652e5f03, invoke, clone, state._function_code(unit_cd40dbf1a1a1.fn____npm_cache_packages_40d85676dee7ae0556_ab652e5f03), (state, capture0,))
                        value_1744 = _roots.keep(value_1741(value_1740))
                        value_1745 = _Cell(value_1744)
                        _stmt_stack[-1].append(value_1745)
                        value_1746 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_1734, value_1735, value_1736, value_1737, value_1738, value_1745)
                        _stmt_stack[-1].append(value_1746)
                        value_1747 = _Cell(value_1746)
                        _stmt_stack[-1].append(value_1747)
                        value_1748 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_1732, value_1733, value_1747)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1749 = local_t2p_l69078_e093432247_1718
                        value_1750 = _storage._copy_722c8d56560652(value_1749, False)
                        _stmt_stack[-1].append(value_1750)
                        value_1751 = _Cell(value_1750)
                        _stmt_stack[-1].append(value_1751)
                        value_1752 = _Cell("count")
                        _stmt_stack[-1].append(value_1752)
                        value_1753 = _Cell("count")
                        _stmt_stack[-1].append(value_1753)
                        value_1754 = _Cell(1.0)
                        _stmt_stack[-1].append(value_1754)
                        value_1755 = _Cell("")
                        _stmt_stack[-1].append(value_1755)
                        value_1756 = _Cell(True)
                        _stmt_stack[-1].append(value_1756)
                        value_1757 = _Cell(True)
                        _stmt_stack[-1].append(value_1757)
                        value_1758 = local_t2p_l68970_e1787bbe3d_127
                        value_1759 = _Cell(value_1758)
                        _stmt_stack[-1].append(value_1759)
                        def value_1760(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return fn____npm_cache_packages_40d85676dee7ae0556_ea1f6ec1e9(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_1761 = capture0.get()
                                value_1762 = _Cell(value_1761)
                                return value_1760(value_1762)
                            return _Function(fn____npm_cache_packages_40d85676dee7ae0556_ea1f6ec1e9, invoke, clone, state._function_code(fn____npm_cache_packages_40d85676dee7ae0556_ea1f6ec1e9), (state, capture0,))
                        value_1763 = _roots.keep(value_1760(value_1759))
                        value_1764 = _Cell(value_1763)
                        _stmt_stack[-1].append(value_1764)
                        value_1765 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_1753, value_1754, value_1755, value_1756, value_1757, value_1764)
                        _stmt_stack[-1].append(value_1765)
                        value_1766 = _Cell(value_1765)
                        _stmt_stack[-1].append(value_1766)
                        value_1767 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_1751, value_1752, value_1766)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1768 = local_t2p_l69078_e093432247_1718
                        value_1769 = _storage._copy_722c8d56560652(value_1768, False)
                        _stmt_stack[-1].append(value_1769)
                        value_1770 = _Cell(value_1769)
                        _stmt_stack[-1].append(value_1770)
                        value_1771 = _Cell("toArray")
                        _stmt_stack[-1].append(value_1771)
                        value_1772 = _Cell("toArray")
                        _stmt_stack[-1].append(value_1772)
                        value_1773 = _Cell(1.0)
                        _stmt_stack[-1].append(value_1773)
                        value_1774 = _Cell("")
                        _stmt_stack[-1].append(value_1774)
                        value_1775 = _Cell(True)
                        _stmt_stack[-1].append(value_1775)
                        value_1776 = _Cell(True)
                        _stmt_stack[-1].append(value_1776)
                        value_1777 = local_t2p_l68970_e1787bbe3d_127
                        value_1778 = _Cell(value_1777)
                        _stmt_stack[-1].append(value_1778)
                        def value_1779(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return unit_11d356512a4f.fn____npm_cache_packages_40d85676dee7ae0556_6c3c4f0732(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_1780 = capture0.get()
                                value_1781 = _Cell(value_1780)
                                return value_1779(value_1781)
                            return _Function(unit_11d356512a4f.fn____npm_cache_packages_40d85676dee7ae0556_6c3c4f0732, invoke, clone, state._function_code(unit_11d356512a4f.fn____npm_cache_packages_40d85676dee7ae0556_6c3c4f0732), (state, capture0,))
                        value_1782 = _roots.keep(value_1779(value_1778))
                        value_1783 = _Cell(value_1782)
                        _stmt_stack[-1].append(value_1783)
                        value_1784 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_1772, value_1773, value_1774, value_1775, value_1776, value_1783)
                        _stmt_stack[-1].append(value_1784)
                        value_1785 = _Cell(value_1784)
                        _stmt_stack[-1].append(value_1785)
                        value_1786 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_1770, value_1771, value_1785)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1787 = local_t2p_l69078_e093432247_1718
                        value_1788 = _storage._copy_722c8d56560652(value_1787, False)
                        _stmt_stack[-1].append(value_1788)
                        value_1789 = _Cell(value_1788)
                        _stmt_stack[-1].append(value_1789)
                        value_1790 = _Cell("only")
                        _stmt_stack[-1].append(value_1790)
                        value_1791 = _Cell("only")
                        _stmt_stack[-1].append(value_1791)
                        value_1792 = _Cell(1.0)
                        _stmt_stack[-1].append(value_1792)
                        value_1793 = _Cell("")
                        _stmt_stack[-1].append(value_1793)
                        value_1794 = _Cell(True)
                        _stmt_stack[-1].append(value_1794)
                        value_1795 = _Cell(True)
                        _stmt_stack[-1].append(value_1795)
                        value_1796 = local_t2p_l68965_88f46ca4c1_82
                        value_1797 = _Cell(value_1796)
                        _stmt_stack[-1].append(value_1797)
                        def value_1798(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return unit_1dc316610b36.fn____npm_cache_packages_40d85676dee7ae0556_5ad59e1299(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_1799 = capture0.get()
                                value_1800 = _Cell(value_1799)
                                return value_1798(value_1800)
                            return _Function(unit_1dc316610b36.fn____npm_cache_packages_40d85676dee7ae0556_5ad59e1299, invoke, clone, state._function_code(unit_1dc316610b36.fn____npm_cache_packages_40d85676dee7ae0556_5ad59e1299), (state, capture0,))
                        value_1801 = _roots.keep(value_1798(value_1797))
                        value_1802 = _Cell(value_1801)
                        _stmt_stack[-1].append(value_1802)
                        value_1803 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_1791, value_1792, value_1793, value_1794, value_1795, value_1802)
                        _stmt_stack[-1].append(value_1803)
                        value_1804 = _Cell(value_1803)
                        _stmt_stack[-1].append(value_1804)
                        value_1805 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_1789, value_1790, value_1804)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1806 = local_t2p_l69078_e093432247_1718
                    value_1807 = _storage._copy_722c8d56560652(value_1806, False)
                    _stmt_stack[-1].append(value_1807)
                    value_1808 = value_1807
                value_1809 = _Cell(value_1808)
                _stmt_stack[-1].append(value_1809)
                value_1810 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1717, value_1809)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_1811 = local_t2p_l68955_a9aee73922_5
                        value_1812 = _Cell(value_1811)
                        _stmt_stack[-1].append(value_1812)
                        value_1813 = _Cell("exports")
                        _stmt_stack[-1].append(value_1813)
                        value_1814 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1812, value_1813)
                        _stmt_stack[-1].append(value_1814)
                        local_t2p_l69079_2f986c105e_1814 = value_1814
                        _roots.scopes[-1].append(local_t2p_l69079_2f986c105e_1814)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1816 = "Activity"
                        value_1817 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1816,))
                        local_t2p_l69080_8d413031db_1817 = value_1817
                        _roots.scopes[-1].append(local_t2p_l69080_8d413031db_1817)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1819 = local_t2p_l68985_2056bd34a1_262
                            value_1820 = _Cell(value_1819)
                            _stmt_stack[-1].append(value_1820)
                            value_1821 = _Cell("REACT_ACTIVITY_TYPE")
                            _stmt_stack[-1].append(value_1821)
                            value_1822 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1820, value_1821)
                            _stmt_stack[-1].append(value_1822)
                            local_t2p_l69081_f3dc091111_1822 = value_1822
                            _roots.scopes[-1].append(local_t2p_l69081_f3dc091111_1822)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_1824 = local_t2p_l69079_2f986c105e_1814
                            value_1825 = _storage._copy_722c8d56560652(value_1824, False)
                            _stmt_stack[-1].append(value_1825)
                            value_1826 = _Cell(value_1825)
                            _stmt_stack[-1].append(value_1826)
                            value_1827 = local_t2p_l69080_8d413031db_1817
                            value_1828 = _storage._copy_722c8d56560652(value_1827, False)
                            _stmt_stack[-1].append(value_1828)
                            value_1829 = _Cell(value_1828)
                            _stmt_stack[-1].append(value_1829)
                            value_1830 = local_t2p_l69081_f3dc091111_1822
                            value_1831 = _storage._copy_722c8d56560652(value_1830, False)
                            _stmt_stack[-1].append(value_1831)
                            value_1832 = _Cell(value_1831)
                            _stmt_stack[-1].append(value_1832)
                            value_1833 = _Cell(True)
                            _stmt_stack[-1].append(value_1833)
                            value_1834 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1826, value_1829, value_1832, value_1833)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1835 = local_t2p_l69081_f3dc091111_1822
                        value_1836 = _storage._copy_722c8d56560652(value_1835, False)
                        _stmt_stack[-1].append(value_1836)
                        value_1837 = value_1836
                    value_1838 = _roots.keep(value_1837)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_1839 = local_t2p_l68955_a9aee73922_5
                        value_1840 = _Cell(value_1839)
                        _stmt_stack[-1].append(value_1840)
                        value_1841 = _Cell("exports")
                        _stmt_stack[-1].append(value_1841)
                        value_1842 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1840, value_1841)
                        _stmt_stack[-1].append(value_1842)
                        local_t2p_l69082_c108c506b6_1842 = value_1842
                        _roots.scopes[-1].append(local_t2p_l69082_c108c506b6_1842)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1844 = "Children"
                        value_1845 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1844,))
                        local_t2p_l69083_1325130e16_1845 = value_1845
                        _roots.scopes[-1].append(local_t2p_l69083_1325130e16_1845)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1847 = local_t2p_l68997_bec3ca9dad_370
                            value_1848 = _Cell(value_1847)
                            _stmt_stack[-1].append(value_1848)
                            value_1849 = _Cell("Children")
                            _stmt_stack[-1].append(value_1849)
                            value_1850 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1848, value_1849)
                            _stmt_stack[-1].append(value_1850)
                            local_t2p_l69084_cd23729a93_1850 = value_1850
                            _roots.scopes[-1].append(local_t2p_l69084_cd23729a93_1850)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_1852 = local_t2p_l69082_c108c506b6_1842
                            value_1853 = _storage._copy_722c8d56560652(value_1852, False)
                            _stmt_stack[-1].append(value_1853)
                            value_1854 = _Cell(value_1853)
                            _stmt_stack[-1].append(value_1854)
                            value_1855 = local_t2p_l69083_1325130e16_1845
                            value_1856 = _storage._copy_722c8d56560652(value_1855, False)
                            _stmt_stack[-1].append(value_1856)
                            value_1857 = _Cell(value_1856)
                            _stmt_stack[-1].append(value_1857)
                            value_1858 = local_t2p_l69084_cd23729a93_1850
                            value_1859 = _storage._copy_722c8d56560652(value_1858, False)
                            _stmt_stack[-1].append(value_1859)
                            value_1860 = _Cell(value_1859)
                            _stmt_stack[-1].append(value_1860)
                            value_1861 = _Cell(True)
                            _stmt_stack[-1].append(value_1861)
                            value_1862 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1854, value_1857, value_1860, value_1861)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1863 = local_t2p_l69084_cd23729a93_1850
                        value_1864 = _storage._copy_722c8d56560652(value_1863, False)
                        _stmt_stack[-1].append(value_1864)
                        value_1865 = value_1864
                    value_1866 = _roots.keep(value_1865)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_1867 = local_t2p_l68955_a9aee73922_5
                        value_1868 = _Cell(value_1867)
                        _stmt_stack[-1].append(value_1868)
                        value_1869 = _Cell("exports")
                        _stmt_stack[-1].append(value_1869)
                        value_1870 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1868, value_1869)
                        _stmt_stack[-1].append(value_1870)
                        local_t2p_l69085_04acd84f81_1870 = value_1870
                        _roots.scopes[-1].append(local_t2p_l69085_04acd84f81_1870)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1872 = "Component"
                        value_1873 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1872,))
                        local_t2p_l69086_5ed39747a8_1873 = value_1873
                        _roots.scopes[-1].append(local_t2p_l69086_5ed39747a8_1873)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1875 = local_t2p_l68959_983bbcb446_28
                            value_1876 = _Cell(value_1875)
                            _stmt_stack[-1].append(value_1876)
                            value_1877 = _Cell("Component")
                            _stmt_stack[-1].append(value_1877)
                            value_1878 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1876, value_1877)
                            _stmt_stack[-1].append(value_1878)
                            local_t2p_l69087_1aee68890a_1878 = value_1878
                            _roots.scopes[-1].append(local_t2p_l69087_1aee68890a_1878)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_1880 = local_t2p_l69085_04acd84f81_1870
                            value_1881 = _storage._copy_722c8d56560652(value_1880, False)
                            _stmt_stack[-1].append(value_1881)
                            value_1882 = _Cell(value_1881)
                            _stmt_stack[-1].append(value_1882)
                            value_1883 = local_t2p_l69086_5ed39747a8_1873
                            value_1884 = _storage._copy_722c8d56560652(value_1883, False)
                            _stmt_stack[-1].append(value_1884)
                            value_1885 = _Cell(value_1884)
                            _stmt_stack[-1].append(value_1885)
                            value_1886 = local_t2p_l69087_1aee68890a_1878
                            value_1887 = _storage._copy_722c8d56560652(value_1886, False)
                            _stmt_stack[-1].append(value_1887)
                            value_1888 = _Cell(value_1887)
                            _stmt_stack[-1].append(value_1888)
                            value_1889 = _Cell(True)
                            _stmt_stack[-1].append(value_1889)
                            value_1890 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1882, value_1885, value_1888, value_1889)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1891 = local_t2p_l69087_1aee68890a_1878
                        value_1892 = _storage._copy_722c8d56560652(value_1891, False)
                        _stmt_stack[-1].append(value_1892)
                        value_1893 = value_1892
                    value_1894 = _roots.keep(value_1893)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_1895 = local_t2p_l68955_a9aee73922_5
                        value_1896 = _Cell(value_1895)
                        _stmt_stack[-1].append(value_1896)
                        value_1897 = _Cell("exports")
                        _stmt_stack[-1].append(value_1897)
                        value_1898 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1896, value_1897)
                        _stmt_stack[-1].append(value_1898)
                        local_t2p_l69088_9207ffa8e2_1898 = value_1898
                        _roots.scopes[-1].append(local_t2p_l69088_9207ffa8e2_1898)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1900 = "Fragment"
                        value_1901 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1900,))
                        local_t2p_l69089_0e99402736_1901 = value_1901
                        _roots.scopes[-1].append(local_t2p_l69089_0e99402736_1901)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1903 = local_t2p_l68976_cbcdb89fb2_181
                            value_1904 = _Cell(value_1903)
                            _stmt_stack[-1].append(value_1904)
                            value_1905 = _Cell("REACT_FRAGMENT_TYPE")
                            _stmt_stack[-1].append(value_1905)
                            value_1906 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1904, value_1905)
                            _stmt_stack[-1].append(value_1906)
                            local_t2p_l69090_6ff9d1b9d3_1906 = value_1906
                            _roots.scopes[-1].append(local_t2p_l69090_6ff9d1b9d3_1906)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_1908 = local_t2p_l69088_9207ffa8e2_1898
                            value_1909 = _storage._copy_722c8d56560652(value_1908, False)
                            _stmt_stack[-1].append(value_1909)
                            value_1910 = _Cell(value_1909)
                            _stmt_stack[-1].append(value_1910)
                            value_1911 = local_t2p_l69089_0e99402736_1901
                            value_1912 = _storage._copy_722c8d56560652(value_1911, False)
                            _stmt_stack[-1].append(value_1912)
                            value_1913 = _Cell(value_1912)
                            _stmt_stack[-1].append(value_1913)
                            value_1914 = local_t2p_l69090_6ff9d1b9d3_1906
                            value_1915 = _storage._copy_722c8d56560652(value_1914, False)
                            _stmt_stack[-1].append(value_1915)
                            value_1916 = _Cell(value_1915)
                            _stmt_stack[-1].append(value_1916)
                            value_1917 = _Cell(True)
                            _stmt_stack[-1].append(value_1917)
                            value_1918 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1910, value_1913, value_1916, value_1917)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1919 = local_t2p_l69090_6ff9d1b9d3_1906
                        value_1920 = _storage._copy_722c8d56560652(value_1919, False)
                        _stmt_stack[-1].append(value_1920)
                        value_1921 = value_1920
                    value_1922 = _roots.keep(value_1921)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_1923 = local_t2p_l68955_a9aee73922_5
                        value_1924 = _Cell(value_1923)
                        _stmt_stack[-1].append(value_1924)
                        value_1925 = _Cell("exports")
                        _stmt_stack[-1].append(value_1925)
                        value_1926 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1924, value_1925)
                        _stmt_stack[-1].append(value_1926)
                        local_t2p_l69091_f40aadc4f8_1926 = value_1926
                        _roots.scopes[-1].append(local_t2p_l69091_f40aadc4f8_1926)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1928 = "Profiler"
                        value_1929 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1928,))
                        local_t2p_l69092_3971481277_1929 = value_1929
                        _roots.scopes[-1].append(local_t2p_l69092_3971481277_1929)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1931 = local_t2p_l68978_c3235f33f5_199
                            value_1932 = _Cell(value_1931)
                            _stmt_stack[-1].append(value_1932)
                            value_1933 = _Cell("REACT_PROFILER_TYPE")
                            _stmt_stack[-1].append(value_1933)
                            value_1934 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1932, value_1933)
                            _stmt_stack[-1].append(value_1934)
                            local_t2p_l69093_1d1aedf595_1934 = value_1934
                            _roots.scopes[-1].append(local_t2p_l69093_1d1aedf595_1934)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_1936 = local_t2p_l69091_f40aadc4f8_1926
                            value_1937 = _storage._copy_722c8d56560652(value_1936, False)
                            _stmt_stack[-1].append(value_1937)
                            value_1938 = _Cell(value_1937)
                            _stmt_stack[-1].append(value_1938)
                            value_1939 = local_t2p_l69092_3971481277_1929
                            value_1940 = _storage._copy_722c8d56560652(value_1939, False)
                            _stmt_stack[-1].append(value_1940)
                            value_1941 = _Cell(value_1940)
                            _stmt_stack[-1].append(value_1941)
                            value_1942 = local_t2p_l69093_1d1aedf595_1934
                            value_1943 = _storage._copy_722c8d56560652(value_1942, False)
                            _stmt_stack[-1].append(value_1943)
                            value_1944 = _Cell(value_1943)
                            _stmt_stack[-1].append(value_1944)
                            value_1945 = _Cell(True)
                            _stmt_stack[-1].append(value_1945)
                            value_1946 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1938, value_1941, value_1944, value_1945)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1947 = local_t2p_l69093_1d1aedf595_1934
                        value_1948 = _storage._copy_722c8d56560652(value_1947, False)
                        _stmt_stack[-1].append(value_1948)
                        value_1949 = value_1948
                    value_1950 = _roots.keep(value_1949)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_1951 = local_t2p_l68955_a9aee73922_5
                        value_1952 = _Cell(value_1951)
                        _stmt_stack[-1].append(value_1952)
                        value_1953 = _Cell("exports")
                        _stmt_stack[-1].append(value_1953)
                        value_1954 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1952, value_1953)
                        _stmt_stack[-1].append(value_1954)
                        local_t2p_l69094_1cb174ddad_1954 = value_1954
                        _roots.scopes[-1].append(local_t2p_l69094_1cb174ddad_1954)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1956 = "PureComponent"
                        value_1957 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1956,))
                        local_t2p_l69095_6157a58141_1957 = value_1957
                        _roots.scopes[-1].append(local_t2p_l69095_6157a58141_1957)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1959 = local_t2p_l68961_682fe7b49c_46
                            value_1960 = _Cell(value_1959)
                            _stmt_stack[-1].append(value_1960)
                            value_1961 = _Cell("PureComponent")
                            _stmt_stack[-1].append(value_1961)
                            value_1962 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1960, value_1961)
                            _stmt_stack[-1].append(value_1962)
                            local_t2p_l69096_054e2a2747_1962 = value_1962
                            _roots.scopes[-1].append(local_t2p_l69096_054e2a2747_1962)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_1964 = local_t2p_l69094_1cb174ddad_1954
                            value_1965 = _storage._copy_722c8d56560652(value_1964, False)
                            _stmt_stack[-1].append(value_1965)
                            value_1966 = _Cell(value_1965)
                            _stmt_stack[-1].append(value_1966)
                            value_1967 = local_t2p_l69095_6157a58141_1957
                            value_1968 = _storage._copy_722c8d56560652(value_1967, False)
                            _stmt_stack[-1].append(value_1968)
                            value_1969 = _Cell(value_1968)
                            _stmt_stack[-1].append(value_1969)
                            value_1970 = local_t2p_l69096_054e2a2747_1962
                            value_1971 = _storage._copy_722c8d56560652(value_1970, False)
                            _stmt_stack[-1].append(value_1971)
                            value_1972 = _Cell(value_1971)
                            _stmt_stack[-1].append(value_1972)
                            value_1973 = _Cell(True)
                            _stmt_stack[-1].append(value_1973)
                            value_1974 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1966, value_1969, value_1972, value_1973)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1975 = local_t2p_l69096_054e2a2747_1962
                        value_1976 = _storage._copy_722c8d56560652(value_1975, False)
                        _stmt_stack[-1].append(value_1976)
                        value_1977 = value_1976
                    value_1978 = _roots.keep(value_1977)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_1979 = local_t2p_l68955_a9aee73922_5
                        value_1980 = _Cell(value_1979)
                        _stmt_stack[-1].append(value_1980)
                        value_1981 = _Cell("exports")
                        _stmt_stack[-1].append(value_1981)
                        value_1982 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1980, value_1981)
                        _stmt_stack[-1].append(value_1982)
                        local_t2p_l69097_efe2e0fa6a_1982 = value_1982
                        _roots.scopes[-1].append(local_t2p_l69097_efe2e0fa6a_1982)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1984 = "StrictMode"
                        value_1985 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1984,))
                        local_t2p_l69098_1efaed90e2_1985 = value_1985
                        _roots.scopes[-1].append(local_t2p_l69098_1efaed90e2_1985)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1987 = local_t2p_l68977_fddb78b366_190
                            value_1988 = _Cell(value_1987)
                            _stmt_stack[-1].append(value_1988)
                            value_1989 = _Cell("REACT_STRICT_MODE_TYPE")
                            _stmt_stack[-1].append(value_1989)
                            value_1990 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1988, value_1989)
                            _stmt_stack[-1].append(value_1990)
                            local_t2p_l69099_e5a359bdc3_1990 = value_1990
                            _roots.scopes[-1].append(local_t2p_l69099_e5a359bdc3_1990)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_1992 = local_t2p_l69097_efe2e0fa6a_1982
                            value_1993 = _storage._copy_722c8d56560652(value_1992, False)
                            _stmt_stack[-1].append(value_1993)
                            value_1994 = _Cell(value_1993)
                            _stmt_stack[-1].append(value_1994)
                            value_1995 = local_t2p_l69098_1efaed90e2_1985
                            value_1996 = _storage._copy_722c8d56560652(value_1995, False)
                            _stmt_stack[-1].append(value_1996)
                            value_1997 = _Cell(value_1996)
                            _stmt_stack[-1].append(value_1997)
                            value_1998 = local_t2p_l69099_e5a359bdc3_1990
                            value_1999 = _storage._copy_722c8d56560652(value_1998, False)
                            _stmt_stack[-1].append(value_1999)
                            value_2000 = _Cell(value_1999)
                            _stmt_stack[-1].append(value_2000)
                            value_2001 = _Cell(True)
                            _stmt_stack[-1].append(value_2001)
                            value_2002 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_1994, value_1997, value_2000, value_2001)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2003 = local_t2p_l69099_e5a359bdc3_1990
                        value_2004 = _storage._copy_722c8d56560652(value_2003, False)
                        _stmt_stack[-1].append(value_2004)
                        value_2005 = value_2004
                    value_2006 = _roots.keep(value_2005)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_2007 = local_t2p_l68955_a9aee73922_5
                        value_2008 = _Cell(value_2007)
                        _stmt_stack[-1].append(value_2008)
                        value_2009 = _Cell("exports")
                        _stmt_stack[-1].append(value_2009)
                        value_2010 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2008, value_2009)
                        _stmt_stack[-1].append(value_2010)
                        local_t2p_l69100_fd5def7bfe_2010 = value_2010
                        _roots.scopes[-1].append(local_t2p_l69100_fd5def7bfe_2010)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_2012 = "Suspense"
                        value_2013 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2012,))
                        local_t2p_l69101_009c8cd63b_2013 = value_2013
                        _roots.scopes[-1].append(local_t2p_l69101_009c8cd63b_2013)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2015 = local_t2p_l68982_254e0015f7_235
                            value_2016 = _Cell(value_2015)
                            _stmt_stack[-1].append(value_2016)
                            value_2017 = _Cell("REACT_SUSPENSE_TYPE")
                            _stmt_stack[-1].append(value_2017)
                            value_2018 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2016, value_2017)
                            _stmt_stack[-1].append(value_2018)
                            local_t2p_l69102_be54550c61_2018 = value_2018
                            _roots.scopes[-1].append(local_t2p_l69102_be54550c61_2018)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_2020 = local_t2p_l69100_fd5def7bfe_2010
                            value_2021 = _storage._copy_722c8d56560652(value_2020, False)
                            _stmt_stack[-1].append(value_2021)
                            value_2022 = _Cell(value_2021)
                            _stmt_stack[-1].append(value_2022)
                            value_2023 = local_t2p_l69101_009c8cd63b_2013
                            value_2024 = _storage._copy_722c8d56560652(value_2023, False)
                            _stmt_stack[-1].append(value_2024)
                            value_2025 = _Cell(value_2024)
                            _stmt_stack[-1].append(value_2025)
                            value_2026 = local_t2p_l69102_be54550c61_2018
                            value_2027 = _storage._copy_722c8d56560652(value_2026, False)
                            _stmt_stack[-1].append(value_2027)
                            value_2028 = _Cell(value_2027)
                            _stmt_stack[-1].append(value_2028)
                            value_2029 = _Cell(True)
                            _stmt_stack[-1].append(value_2029)
                            value_2030 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_2022, value_2025, value_2028, value_2029)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2031 = local_t2p_l69102_be54550c61_2018
                        value_2032 = _storage._copy_722c8d56560652(value_2031, False)
                        _stmt_stack[-1].append(value_2032)
                        value_2033 = value_2032
                    value_2034 = _roots.keep(value_2033)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_2035 = local_t2p_l68955_a9aee73922_5
                        value_2036 = _Cell(value_2035)
                        _stmt_stack[-1].append(value_2036)
                        value_2037 = _Cell("exports")
                        _stmt_stack[-1].append(value_2037)
                        value_2038 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2036, value_2037)
                        _stmt_stack[-1].append(value_2038)
                        local_t2p_l69103_f0936969dc_2038 = value_2038
                        _roots.scopes[-1].append(local_t2p_l69103_f0936969dc_2038)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_2040 = "ViewTransition"
                        value_2041 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2040,))
                        local_t2p_l69104_88c42ab953_2041 = value_2041
                        _roots.scopes[-1].append(local_t2p_l69104_88c42ab953_2041)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2043 = local_t2p_l68986_f2ec914ba4_271
                            value_2044 = _Cell(value_2043)
                            _stmt_stack[-1].append(value_2044)
                            value_2045 = _Cell("REACT_VIEW_TRANSITION_TYPE")
                            _stmt_stack[-1].append(value_2045)
                            value_2046 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2044, value_2045)
                            _stmt_stack[-1].append(value_2046)
                            local_t2p_l69105_a5a59f79f7_2046 = value_2046
                            _roots.scopes[-1].append(local_t2p_l69105_a5a59f79f7_2046)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_2048 = local_t2p_l69103_f0936969dc_2038
                            value_2049 = _storage._copy_722c8d56560652(value_2048, False)
                            _stmt_stack[-1].append(value_2049)
                            value_2050 = _Cell(value_2049)
                            _stmt_stack[-1].append(value_2050)
                            value_2051 = local_t2p_l69104_88c42ab953_2041
                            value_2052 = _storage._copy_722c8d56560652(value_2051, False)
                            _stmt_stack[-1].append(value_2052)
                            value_2053 = _Cell(value_2052)
                            _stmt_stack[-1].append(value_2053)
                            value_2054 = local_t2p_l69105_a5a59f79f7_2046
                            value_2055 = _storage._copy_722c8d56560652(value_2054, False)
                            _stmt_stack[-1].append(value_2055)
                            value_2056 = _Cell(value_2055)
                            _stmt_stack[-1].append(value_2056)
                            value_2057 = _Cell(True)
                            _stmt_stack[-1].append(value_2057)
                            value_2058 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_2050, value_2053, value_2056, value_2057)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2059 = local_t2p_l69105_a5a59f79f7_2046
                        value_2060 = _storage._copy_722c8d56560652(value_2059, False)
                        _stmt_stack[-1].append(value_2060)
                        value_2061 = value_2060
                    value_2062 = _roots.keep(value_2061)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_2063 = local_t2p_l68955_a9aee73922_5
                        value_2064 = _Cell(value_2063)
                        _stmt_stack[-1].append(value_2064)
                        value_2065 = _Cell("exports")
                        _stmt_stack[-1].append(value_2065)
                        value_2066 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2064, value_2065)
                        _stmt_stack[-1].append(value_2066)
                        local_t2p_l69106_773b05bc21_2066 = value_2066
                        _roots.scopes[-1].append(local_t2p_l69106_773b05bc21_2066)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_2068 = "__CLIENT_INTERNALS_DO_NOT_USE_OR_WARN_USERS_THEY_CANNOT_UPGRADE"
                        value_2069 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2068,))
                        local_t2p_l69107_8df5869b7e_2069 = value_2069
                        _roots.scopes[-1].append(local_t2p_l69107_8df5869b7e_2069)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2071 = local_t2p_l68993_7091bc5e89_334
                            value_2072 = _Cell(value_2071)
                            _stmt_stack[-1].append(value_2072)
                            value_2073 = _Cell("ReactSharedInternals")
                            _stmt_stack[-1].append(value_2073)
                            value_2074 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2072, value_2073)
                            _stmt_stack[-1].append(value_2074)
                            local_t2p_l69108_679acf7161_2074 = value_2074
                            _roots.scopes[-1].append(local_t2p_l69108_679acf7161_2074)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_2076 = local_t2p_l69106_773b05bc21_2066
                            value_2077 = _storage._copy_722c8d56560652(value_2076, False)
                            _stmt_stack[-1].append(value_2077)
                            value_2078 = _Cell(value_2077)
                            _stmt_stack[-1].append(value_2078)
                            value_2079 = local_t2p_l69107_8df5869b7e_2069
                            value_2080 = _storage._copy_722c8d56560652(value_2079, False)
                            _stmt_stack[-1].append(value_2080)
                            value_2081 = _Cell(value_2080)
                            _stmt_stack[-1].append(value_2081)
                            value_2082 = local_t2p_l69108_679acf7161_2074
                            value_2083 = _storage._copy_722c8d56560652(value_2082, False)
                            _stmt_stack[-1].append(value_2083)
                            value_2084 = _Cell(value_2083)
                            _stmt_stack[-1].append(value_2084)
                            value_2085 = _Cell(True)
                            _stmt_stack[-1].append(value_2085)
                            value_2086 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_2078, value_2081, value_2084, value_2085)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2087 = local_t2p_l69108_679acf7161_2074
                        value_2088 = _storage._copy_722c8d56560652(value_2087, False)
                        _stmt_stack[-1].append(value_2088)
                        value_2089 = value_2088
                    value_2090 = _roots.keep(value_2089)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_2091 = local_t2p_l68955_a9aee73922_5
                        value_2092 = _Cell(value_2091)
                        _stmt_stack[-1].append(value_2092)
                        value_2093 = _Cell("exports")
                        _stmt_stack[-1].append(value_2093)
                        value_2094 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2092, value_2093)
                        _stmt_stack[-1].append(value_2094)
                        local_t2p_l69109_5d0205c3c9_2094 = value_2094
                        _roots.scopes[-1].append(local_t2p_l69109_5d0205c3c9_2094)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_2096 = "__COMPILER_RUNTIME"
                        value_2097 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2096,))
                        local_t2p_l69110_a862a6213b_2097 = value_2097
                        _roots.scopes[-1].append(local_t2p_l69110_a862a6213b_2097)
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
                                    value_2099 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                    _stmt_stack[-1].append(value_2099)
                                    local_t2p_l69111_6324551b55_2099 = value_2099
                                    _roots.scopes[-1].append(local_t2p_l69111_6324551b55_2099)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_2101 = local_t2p_l69111_6324551b55_2099
                                    value_2102 = _storage._copy_722c8d56560652(value_2101, False)
                                    _stmt_stack[-1].append(value_2102)
                                    value_2103 = _Cell(value_2102)
                                    _stmt_stack[-1].append(value_2103)
                                    value_2104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                    _stmt_stack[-1].append(value_2104)
                                    value_2105 = _Cell(value_2104)
                                    _stmt_stack[-1].append(value_2105)
                                    value_2106 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsLiteralPrototype_21443__f38fd9ee8b(state, value_2103, value_2105)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_2107 = local_t2p_l69111_6324551b55_2099
                                    value_2108 = _storage._copy_722c8d56560652(value_2107, False)
                                    _stmt_stack[-1].append(value_2108)
                                    value_2109 = _Cell(value_2108)
                                    _stmt_stack[-1].append(value_2109)
                                    value_2110 = _Cell("c")
                                    _stmt_stack[-1].append(value_2110)
                                    value_2111 = _Cell("c")
                                    _stmt_stack[-1].append(value_2111)
                                    value_2112 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_2112)
                                    value_2113 = _Cell("")
                                    _stmt_stack[-1].append(value_2113)
                                    value_2114 = _Cell(True)
                                    _stmt_stack[-1].append(value_2114)
                                    value_2115 = _Cell(True)
                                    _stmt_stack[-1].append(value_2115)
                                    value_2116 = local_t2p_l68993_7091bc5e89_334
                                    value_2117 = _Cell(value_2116)
                                    _stmt_stack[-1].append(value_2117)
                                    def value_2118(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_b09022755016.fn____npm_cache_packages_40d85676dee7ae0556_b775f250e7(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_2119 = capture0.get()
                                            value_2120 = _Cell(value_2119)
                                            return value_2118(value_2120)
                                        return _Function(unit_b09022755016.fn____npm_cache_packages_40d85676dee7ae0556_b775f250e7, invoke, clone, state._function_code(unit_b09022755016.fn____npm_cache_packages_40d85676dee7ae0556_b775f250e7), (state, capture0,))
                                    value_2121 = _roots.keep(value_2118(value_2117))
                                    value_2122 = _Cell(value_2121)
                                    _stmt_stack[-1].append(value_2122)
                                    value_2123 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_2111, value_2112, value_2113, value_2114, value_2115, value_2122)
                                    _stmt_stack[-1].append(value_2123)
                                    value_2124 = _Cell(value_2123)
                                    _stmt_stack[-1].append(value_2124)
                                    value_2125 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_2109, value_2110, value_2124)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_2126 = local_t2p_l69111_6324551b55_2099
                                value_2127 = _storage._copy_722c8d56560652(value_2126, False)
                                _stmt_stack[-1].append(value_2127)
                                value_2128 = value_2127
                            local_t2p_l69112_4c81393649_2128 = value_2128
                            _roots.scopes[-1].append(local_t2p_l69112_4c81393649_2128)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_2130 = local_t2p_l69109_5d0205c3c9_2094
                            value_2131 = _storage._copy_722c8d56560652(value_2130, False)
                            _stmt_stack[-1].append(value_2131)
                            value_2132 = _Cell(value_2131)
                            _stmt_stack[-1].append(value_2132)
                            value_2133 = local_t2p_l69110_a862a6213b_2097
                            value_2134 = _storage._copy_722c8d56560652(value_2133, False)
                            _stmt_stack[-1].append(value_2134)
                            value_2135 = _Cell(value_2134)
                            _stmt_stack[-1].append(value_2135)
                            value_2136 = local_t2p_l69112_4c81393649_2128
                            value_2137 = _storage._copy_722c8d56560652(value_2136, False)
                            _stmt_stack[-1].append(value_2137)
                            value_2138 = _Cell(value_2137)
                            _stmt_stack[-1].append(value_2138)
                            value_2139 = _Cell(True)
                            _stmt_stack[-1].append(value_2139)
                            value_2140 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_2132, value_2135, value_2138, value_2139)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2141 = local_t2p_l69112_4c81393649_2128
                        value_2142 = _storage._copy_722c8d56560652(value_2141, False)
                        _stmt_stack[-1].append(value_2142)
                        value_2143 = value_2142
                    value_2144 = _roots.keep(value_2143)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_2145 = local_t2p_l68955_a9aee73922_5
                        value_2146 = _Cell(value_2145)
                        _stmt_stack[-1].append(value_2146)
                        value_2147 = _Cell("exports")
                        _stmt_stack[-1].append(value_2147)
                        value_2148 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2146, value_2147)
                        _stmt_stack[-1].append(value_2148)
                        local_t2p_l69113_0dc314ee0f_2148 = value_2148
                        _roots.scopes[-1].append(local_t2p_l69113_0dc314ee0f_2148)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_2150 = "addTransitionType"
                        value_2151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2150,))
                        local_t2p_l69114_5cd583f491_2151 = value_2151
                        _roots.scopes[-1].append(local_t2p_l69114_5cd583f491_2151)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2153 = local_t2p_l68973_393c008c31_154
                            value_2154 = _Cell(value_2153)
                            _stmt_stack[-1].append(value_2154)
                            value_2155 = _Cell("addTransitionType")
                            _stmt_stack[-1].append(value_2155)
                            value_2156 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2154, value_2155)
                            _stmt_stack[-1].append(value_2156)
                            local_t2p_l69115_848c2b5606_2156 = value_2156
                            _roots.scopes[-1].append(local_t2p_l69115_848c2b5606_2156)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_2158 = local_t2p_l69113_0dc314ee0f_2148
                            value_2159 = _storage._copy_722c8d56560652(value_2158, False)
                            _stmt_stack[-1].append(value_2159)
                            value_2160 = _Cell(value_2159)
                            _stmt_stack[-1].append(value_2160)
                            value_2161 = local_t2p_l69114_5cd583f491_2151
                            value_2162 = _storage._copy_722c8d56560652(value_2161, False)
                            _stmt_stack[-1].append(value_2162)
                            value_2163 = _Cell(value_2162)
                            _stmt_stack[-1].append(value_2163)
                            value_2164 = local_t2p_l69115_848c2b5606_2156
                            value_2165 = _storage._copy_722c8d56560652(value_2164, False)
                            _stmt_stack[-1].append(value_2165)
                            value_2166 = _Cell(value_2165)
                            _stmt_stack[-1].append(value_2166)
                            value_2167 = _Cell(True)
                            _stmt_stack[-1].append(value_2167)
                            value_2168 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_2160, value_2163, value_2166, value_2167)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2169 = local_t2p_l69115_848c2b5606_2156
                        value_2170 = _storage._copy_722c8d56560652(value_2169, False)
                        _stmt_stack[-1].append(value_2170)
                        value_2171 = value_2170
                    value_2172 = _roots.keep(value_2171)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_2173 = local_t2p_l68955_a9aee73922_5
                        value_2174 = _Cell(value_2173)
                        _stmt_stack[-1].append(value_2174)
                        value_2175 = _Cell("exports")
                        _stmt_stack[-1].append(value_2175)
                        value_2176 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2174, value_2175)
                        _stmt_stack[-1].append(value_2176)
                        local_t2p_l69116_e85280724f_2176 = value_2176
                        _roots.scopes[-1].append(local_t2p_l69116_e85280724f_2176)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_2178 = "cache"
                        value_2179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2178,))
                        local_t2p_l69117_5286bb39e4_2179 = value_2179
                        _roots.scopes[-1].append(local_t2p_l69117_5286bb39e4_2179)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2181 = _Cell("")
                            _stmt_stack[-1].append(value_2181)
                            value_2182 = _Cell(1.0)
                            _stmt_stack[-1].append(value_2182)
                            value_2183 = _Cell("")
                            _stmt_stack[-1].append(value_2183)
                            value_2184 = _Cell(True)
                            _stmt_stack[-1].append(value_2184)
                            value_2185 = _Cell(True)
                            _stmt_stack[-1].append(value_2185)
                            def value_2186():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_090780a643c1.fn____npm_cache_packages_40d85676dee7ae0556_333bd357ee(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_2186()
                                return _Function(unit_090780a643c1.fn____npm_cache_packages_40d85676dee7ae0556_333bd357ee, invoke, clone, state._function_code(unit_090780a643c1.fn____npm_cache_packages_40d85676dee7ae0556_333bd357ee), (state, ))
                            value_2187 = _roots.keep(value_2186())
                            value_2188 = _Cell(value_2187)
                            _stmt_stack[-1].append(value_2188)
                            value_2189 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_2181, value_2182, value_2183, value_2184, value_2185, value_2188)
                            _stmt_stack[-1].append(value_2189)
                            local_t2p_l69118_a80496f811_2189 = value_2189
                            _roots.scopes[-1].append(local_t2p_l69118_a80496f811_2189)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_2191 = local_t2p_l69116_e85280724f_2176
                            value_2192 = _storage._copy_722c8d56560652(value_2191, False)
                            _stmt_stack[-1].append(value_2192)
                            value_2193 = _Cell(value_2192)
                            _stmt_stack[-1].append(value_2193)
                            value_2194 = local_t2p_l69117_5286bb39e4_2179
                            value_2195 = _storage._copy_722c8d56560652(value_2194, False)
                            _stmt_stack[-1].append(value_2195)
                            value_2196 = _Cell(value_2195)
                            _stmt_stack[-1].append(value_2196)
                            value_2197 = local_t2p_l69118_a80496f811_2189
                            value_2198 = _storage._copy_722c8d56560652(value_2197, False)
                            _stmt_stack[-1].append(value_2198)
                            value_2199 = _Cell(value_2198)
                            _stmt_stack[-1].append(value_2199)
                            value_2200 = _Cell(True)
                            _stmt_stack[-1].append(value_2200)
                            value_2201 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_2193, value_2196, value_2199, value_2200)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2202 = local_t2p_l69118_a80496f811_2189
                        value_2203 = _storage._copy_722c8d56560652(value_2202, False)
                        _stmt_stack[-1].append(value_2203)
                        value_2204 = value_2203
                    value_2205 = _roots.keep(value_2204)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_2206 = local_t2p_l68955_a9aee73922_5
                        value_2207 = _Cell(value_2206)
                        _stmt_stack[-1].append(value_2207)
                        value_2208 = _Cell("exports")
                        _stmt_stack[-1].append(value_2208)
                        value_2209 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2207, value_2208)
                        _stmt_stack[-1].append(value_2209)
                        local_t2p_l69119_0b22ed3ff0_2209 = value_2209
                        _roots.scopes[-1].append(local_t2p_l69119_0b22ed3ff0_2209)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_2211 = "cacheSignal"
                        value_2212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2211,))
                        local_t2p_l69120_16ca6557a4_2212 = value_2212
                        _roots.scopes[-1].append(local_t2p_l69120_16ca6557a4_2212)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2214 = _Cell("")
                            _stmt_stack[-1].append(value_2214)
                            value_2215 = _Cell(0.0)
                            _stmt_stack[-1].append(value_2215)
                            value_2216 = _Cell("")
                            _stmt_stack[-1].append(value_2216)
                            value_2217 = _Cell(True)
                            _stmt_stack[-1].append(value_2217)
                            value_2218 = _Cell(True)
                            _stmt_stack[-1].append(value_2218)
                            def value_2219():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_4f305b13f833.fn____npm_cache_packages_40d85676dee7ae0556_6e92b49cb3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_2219()
                                return _Function(unit_4f305b13f833.fn____npm_cache_packages_40d85676dee7ae0556_6e92b49cb3, invoke, clone, state._function_code(unit_4f305b13f833.fn____npm_cache_packages_40d85676dee7ae0556_6e92b49cb3), (state, ))
                            value_2220 = _roots.keep(value_2219())
                            value_2221 = _Cell(value_2220)
                            _stmt_stack[-1].append(value_2221)
                            value_2222 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_2214, value_2215, value_2216, value_2217, value_2218, value_2221)
                            _stmt_stack[-1].append(value_2222)
                            local_t2p_l69121_30e683726c_2222 = value_2222
                            _roots.scopes[-1].append(local_t2p_l69121_30e683726c_2222)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_2224 = local_t2p_l69119_0b22ed3ff0_2209
                            value_2225 = _storage._copy_722c8d56560652(value_2224, False)
                            _stmt_stack[-1].append(value_2225)
                            value_2226 = _Cell(value_2225)
                            _stmt_stack[-1].append(value_2226)
                            value_2227 = local_t2p_l69120_16ca6557a4_2212
                            value_2228 = _storage._copy_722c8d56560652(value_2227, False)
                            _stmt_stack[-1].append(value_2228)
                            value_2229 = _Cell(value_2228)
                            _stmt_stack[-1].append(value_2229)
                            value_2230 = local_t2p_l69121_30e683726c_2222
                            value_2231 = _storage._copy_722c8d56560652(value_2230, False)
                            _stmt_stack[-1].append(value_2231)
                            value_2232 = _Cell(value_2231)
                            _stmt_stack[-1].append(value_2232)
                            value_2233 = _Cell(True)
                            _stmt_stack[-1].append(value_2233)
                            value_2234 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_2226, value_2229, value_2232, value_2233)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2235 = local_t2p_l69121_30e683726c_2222
                        value_2236 = _storage._copy_722c8d56560652(value_2235, False)
                        _stmt_stack[-1].append(value_2236)
                        value_2237 = value_2236
                    value_2238 = _roots.keep(value_2237)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_2239 = local_t2p_l68955_a9aee73922_5
                        value_2240 = _Cell(value_2239)
                        _stmt_stack[-1].append(value_2240)
                        value_2241 = _Cell("exports")
                        _stmt_stack[-1].append(value_2241)
                        value_2242 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2240, value_2241)
                        _stmt_stack[-1].append(value_2242)
                        local_t2p_l69122_0ee6150ea6_2242 = value_2242
                        _roots.scopes[-1].append(local_t2p_l69122_0ee6150ea6_2242)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_2244 = "cloneElement"
                        value_2245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2244,))
                        local_t2p_l69123_e1984c0beb_2245 = value_2245
                        _roots.scopes[-1].append(local_t2p_l69123_e1984c0beb_2245)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2247 = _Cell("")
                            _stmt_stack[-1].append(value_2247)
                            value_2248 = _Cell(3.0)
                            _stmt_stack[-1].append(value_2248)
                            value_2249 = _Cell("")
                            _stmt_stack[-1].append(value_2249)
                            value_2250 = _Cell(True)
                            _stmt_stack[-1].append(value_2250)
                            value_2251 = _Cell(True)
                            _stmt_stack[-1].append(value_2251)
                            value_2252 = local_t2p_l68989_d663adc8cb_298
                            value_2253 = _Cell(value_2252)
                            _stmt_stack[-1].append(value_2253)
                            value_2254 = local_t2p_l68994_6f50551048_343
                            value_2255 = _Cell(value_2254)
                            _stmt_stack[-1].append(value_2255)
                            value_2256 = local_t2p_l68963_ce17495d63_64
                            value_2257 = _Cell(value_2256)
                            _stmt_stack[-1].append(value_2257)
                            def value_2258(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return unit_e2652c611e83.fn____npm_cache_packages_40d85676dee7ae0556_836b9048ee(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_2259 = capture0.get()
                                    value_2260 = _Cell(value_2259)
                                    value_2261 = capture1.get()
                                    value_2262 = _Cell(value_2261)
                                    value_2263 = capture2.get()
                                    value_2264 = _Cell(value_2263)
                                    return value_2258(value_2260, value_2262, value_2264)
                                return _Function(unit_e2652c611e83.fn____npm_cache_packages_40d85676dee7ae0556_836b9048ee, invoke, clone, state._function_code(unit_e2652c611e83.fn____npm_cache_packages_40d85676dee7ae0556_836b9048ee), (state, capture0, capture1, capture2,))
                            value_2265 = _roots.keep(value_2258(value_2253, value_2255, value_2257))
                            value_2266 = _Cell(value_2265)
                            _stmt_stack[-1].append(value_2266)
                            value_2267 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_2247, value_2248, value_2249, value_2250, value_2251, value_2266)
                            _stmt_stack[-1].append(value_2267)
                            local_t2p_l69124_eec09a3a80_2267 = value_2267
                            _roots.scopes[-1].append(local_t2p_l69124_eec09a3a80_2267)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_2269 = local_t2p_l69122_0ee6150ea6_2242
                            value_2270 = _storage._copy_722c8d56560652(value_2269, False)
                            _stmt_stack[-1].append(value_2270)
                            value_2271 = _Cell(value_2270)
                            _stmt_stack[-1].append(value_2271)
                            value_2272 = local_t2p_l69123_e1984c0beb_2245
                            value_2273 = _storage._copy_722c8d56560652(value_2272, False)
                            _stmt_stack[-1].append(value_2273)
                            value_2274 = _Cell(value_2273)
                            _stmt_stack[-1].append(value_2274)
                            value_2275 = local_t2p_l69124_eec09a3a80_2267
                            value_2276 = _storage._copy_722c8d56560652(value_2275, False)
                            _stmt_stack[-1].append(value_2276)
                            value_2277 = _Cell(value_2276)
                            _stmt_stack[-1].append(value_2277)
                            value_2278 = _Cell(True)
                            _stmt_stack[-1].append(value_2278)
                            value_2279 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_2271, value_2274, value_2277, value_2278)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2280 = local_t2p_l69124_eec09a3a80_2267
                        value_2281 = _storage._copy_722c8d56560652(value_2280, False)
                        _stmt_stack[-1].append(value_2281)
                        value_2282 = value_2281
                    value_2283 = _roots.keep(value_2282)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_2284 = local_t2p_l68955_a9aee73922_5
                        value_2285 = _Cell(value_2284)
                        _stmt_stack[-1].append(value_2285)
                        value_2286 = _Cell("exports")
                        _stmt_stack[-1].append(value_2286)
                        value_2287 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2285, value_2286)
                        _stmt_stack[-1].append(value_2287)
                        local_t2p_l69125_a73cf8f07e_2287 = value_2287
                        _roots.scopes[-1].append(local_t2p_l69125_a73cf8f07e_2287)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_2289 = "createContext"
                        value_2290 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2289,))
                        local_t2p_l69126_6439375c2b_2290 = value_2290
                        _roots.scopes[-1].append(local_t2p_l69126_6439375c2b_2290)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2292 = _Cell("")
                            _stmt_stack[-1].append(value_2292)
                            value_2293 = _Cell(1.0)
                            _stmt_stack[-1].append(value_2293)
                            value_2294 = _Cell("")
                            _stmt_stack[-1].append(value_2294)
                            value_2295 = _Cell(True)
                            _stmt_stack[-1].append(value_2295)
                            value_2296 = _Cell(True)
                            _stmt_stack[-1].append(value_2296)
                            value_2297 = local_t2p_l68980_c3135237db_217
                            value_2298 = _Cell(value_2297)
                            _stmt_stack[-1].append(value_2298)
                            value_2299 = local_t2p_l68979_885d41ca1e_208
                            value_2300 = _Cell(value_2299)
                            _stmt_stack[-1].append(value_2300)
                            def value_2301(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return fn____npm_cache_packages_40d85676dee7ae0556_6b5b1756bb(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_2302 = capture0.get()
                                    value_2303 = _Cell(value_2302)
                                    value_2304 = capture1.get()
                                    value_2305 = _Cell(value_2304)
                                    return value_2301(value_2303, value_2305)
                                return _Function(fn____npm_cache_packages_40d85676dee7ae0556_6b5b1756bb, invoke, clone, state._function_code(fn____npm_cache_packages_40d85676dee7ae0556_6b5b1756bb), (state, capture0, capture1,))
                            value_2306 = _roots.keep(value_2301(value_2298, value_2300))
                            value_2307 = _Cell(value_2306)
                            _stmt_stack[-1].append(value_2307)
                            value_2308 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_2292, value_2293, value_2294, value_2295, value_2296, value_2307)
                            _stmt_stack[-1].append(value_2308)
                            local_t2p_l69127_de176447ec_2308 = value_2308
                            _roots.scopes[-1].append(local_t2p_l69127_de176447ec_2308)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_2310 = local_t2p_l69125_a73cf8f07e_2287
                            value_2311 = _storage._copy_722c8d56560652(value_2310, False)
                            _stmt_stack[-1].append(value_2311)
                            value_2312 = _Cell(value_2311)
                            _stmt_stack[-1].append(value_2312)
                            value_2313 = local_t2p_l69126_6439375c2b_2290
                            value_2314 = _storage._copy_722c8d56560652(value_2313, False)
                            _stmt_stack[-1].append(value_2314)
                            value_2315 = _Cell(value_2314)
                            _stmt_stack[-1].append(value_2315)
                            value_2316 = local_t2p_l69127_de176447ec_2308
                            value_2317 = _storage._copy_722c8d56560652(value_2316, False)
                            _stmt_stack[-1].append(value_2317)
                            value_2318 = _Cell(value_2317)
                            _stmt_stack[-1].append(value_2318)
                            value_2319 = _Cell(True)
                            _stmt_stack[-1].append(value_2319)
                            value_2320 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_2312, value_2315, value_2318, value_2319)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2321 = local_t2p_l69127_de176447ec_2308
                        value_2322 = _storage._copy_722c8d56560652(value_2321, False)
                        _stmt_stack[-1].append(value_2322)
                        value_2323 = value_2322
                    value_2324 = _roots.keep(value_2323)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_2325 = local_t2p_l68955_a9aee73922_5
                        value_2326 = _Cell(value_2325)
                        _stmt_stack[-1].append(value_2326)
                        value_2327 = _Cell("exports")
                        _stmt_stack[-1].append(value_2327)
                        value_2328 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2326, value_2327)
                        _stmt_stack[-1].append(value_2328)
                        local_t2p_l69128_6324212b77_2328 = value_2328
                        _roots.scopes[-1].append(local_t2p_l69128_6324212b77_2328)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_2330 = "createElement"
                        value_2331 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2330,))
                        local_t2p_l69129_3e03171e6b_2331 = value_2331
                        _roots.scopes[-1].append(local_t2p_l69129_3e03171e6b_2331)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2333 = _Cell("")
                            _stmt_stack[-1].append(value_2333)
                            value_2334 = _Cell(3.0)
                            _stmt_stack[-1].append(value_2334)
                            value_2335 = _Cell("")
                            _stmt_stack[-1].append(value_2335)
                            value_2336 = _Cell(True)
                            _stmt_stack[-1].append(value_2336)
                            value_2337 = _Cell(True)
                            _stmt_stack[-1].append(value_2337)
                            value_2338 = local_t2p_l68994_6f50551048_343
                            value_2339 = _Cell(value_2338)
                            _stmt_stack[-1].append(value_2339)
                            value_2340 = local_t2p_l68963_ce17495d63_64
                            value_2341 = _Cell(value_2340)
                            _stmt_stack[-1].append(value_2341)
                            def value_2342(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_17b7e9211340.fn____npm_cache_packages_40d85676dee7ae0556_327ae5c872(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_2343 = capture0.get()
                                    value_2344 = _Cell(value_2343)
                                    value_2345 = capture1.get()
                                    value_2346 = _Cell(value_2345)
                                    return value_2342(value_2344, value_2346)
                                return _Function(unit_17b7e9211340.fn____npm_cache_packages_40d85676dee7ae0556_327ae5c872, invoke, clone, state._function_code(unit_17b7e9211340.fn____npm_cache_packages_40d85676dee7ae0556_327ae5c872), (state, capture0, capture1,))
                            value_2347 = _roots.keep(value_2342(value_2339, value_2341))
                            value_2348 = _Cell(value_2347)
                            _stmt_stack[-1].append(value_2348)
                            value_2349 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_2333, value_2334, value_2335, value_2336, value_2337, value_2348)
                            _stmt_stack[-1].append(value_2349)
                            local_t2p_l69130_1e7ae0e229_2349 = value_2349
                            _roots.scopes[-1].append(local_t2p_l69130_1e7ae0e229_2349)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_2351 = local_t2p_l69128_6324212b77_2328
                            value_2352 = _storage._copy_722c8d56560652(value_2351, False)
                            _stmt_stack[-1].append(value_2352)
                            value_2353 = _Cell(value_2352)
                            _stmt_stack[-1].append(value_2353)
                            value_2354 = local_t2p_l69129_3e03171e6b_2331
                            value_2355 = _storage._copy_722c8d56560652(value_2354, False)
                            _stmt_stack[-1].append(value_2355)
                            value_2356 = _Cell(value_2355)
                            _stmt_stack[-1].append(value_2356)
                            value_2357 = local_t2p_l69130_1e7ae0e229_2349
                            value_2358 = _storage._copy_722c8d56560652(value_2357, False)
                            _stmt_stack[-1].append(value_2358)
                            value_2359 = _Cell(value_2358)
                            _stmt_stack[-1].append(value_2359)
                            value_2360 = _Cell(True)
                            _stmt_stack[-1].append(value_2360)
                            value_2361 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_2353, value_2356, value_2359, value_2360)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2362 = local_t2p_l69130_1e7ae0e229_2349
                        value_2363 = _storage._copy_722c8d56560652(value_2362, False)
                        _stmt_stack[-1].append(value_2363)
                        value_2364 = value_2363
                    value_2365 = _roots.keep(value_2364)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_2366 = local_t2p_l68955_a9aee73922_5
                        value_2367 = _Cell(value_2366)
                        _stmt_stack[-1].append(value_2367)
                        value_2368 = _Cell("exports")
                        _stmt_stack[-1].append(value_2368)
                        value_2369 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2367, value_2368)
                        _stmt_stack[-1].append(value_2369)
                        local_t2p_l69131_236a8ea372_2369 = value_2369
                        _roots.scopes[-1].append(local_t2p_l69131_236a8ea372_2369)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_2371 = "createRef"
                        value_2372 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2371,))
                        local_t2p_l69132_99bb150174_2372 = value_2372
                        _roots.scopes[-1].append(local_t2p_l69132_99bb150174_2372)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2374 = _Cell("")
                            _stmt_stack[-1].append(value_2374)
                            value_2375 = _Cell(0.0)
                            _stmt_stack[-1].append(value_2375)
                            value_2376 = _Cell("")
                            _stmt_stack[-1].append(value_2376)
                            value_2377 = _Cell(True)
                            _stmt_stack[-1].append(value_2377)
                            value_2378 = _Cell(True)
                            _stmt_stack[-1].append(value_2378)
                            def value_2379():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_17b7e9211340.fn____npm_cache_packages_40d85676dee7ae0556_910dbe9b46(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_2379()
                                return _Function(unit_17b7e9211340.fn____npm_cache_packages_40d85676dee7ae0556_910dbe9b46, invoke, clone, state._function_code(unit_17b7e9211340.fn____npm_cache_packages_40d85676dee7ae0556_910dbe9b46), (state, ))
                            value_2380 = _roots.keep(value_2379())
                            value_2381 = _Cell(value_2380)
                            _stmt_stack[-1].append(value_2381)
                            value_2382 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_2374, value_2375, value_2376, value_2377, value_2378, value_2381)
                            _stmt_stack[-1].append(value_2382)
                            local_t2p_l69133_76234f8b4a_2382 = value_2382
                            _roots.scopes[-1].append(local_t2p_l69133_76234f8b4a_2382)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_2384 = local_t2p_l69131_236a8ea372_2369
                            value_2385 = _storage._copy_722c8d56560652(value_2384, False)
                            _stmt_stack[-1].append(value_2385)
                            value_2386 = _Cell(value_2385)
                            _stmt_stack[-1].append(value_2386)
                            value_2387 = local_t2p_l69132_99bb150174_2372
                            value_2388 = _storage._copy_722c8d56560652(value_2387, False)
                            _stmt_stack[-1].append(value_2388)
                            value_2389 = _Cell(value_2388)
                            _stmt_stack[-1].append(value_2389)
                            value_2390 = local_t2p_l69133_76234f8b4a_2382
                            value_2391 = _storage._copy_722c8d56560652(value_2390, False)
                            _stmt_stack[-1].append(value_2391)
                            value_2392 = _Cell(value_2391)
                            _stmt_stack[-1].append(value_2392)
                            value_2393 = _Cell(True)
                            _stmt_stack[-1].append(value_2393)
                            value_2394 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_2386, value_2389, value_2392, value_2393)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2395 = local_t2p_l69133_76234f8b4a_2382
                        value_2396 = _storage._copy_722c8d56560652(value_2395, False)
                        _stmt_stack[-1].append(value_2396)
                        value_2397 = value_2396
                    value_2398 = _roots.keep(value_2397)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_2399 = local_t2p_l68955_a9aee73922_5
                        value_2400 = _Cell(value_2399)
                        _stmt_stack[-1].append(value_2400)
                        value_2401 = _Cell("exports")
                        _stmt_stack[-1].append(value_2401)
                        value_2402 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2400, value_2401)
                        _stmt_stack[-1].append(value_2402)
                        local_t2p_l69134_dc1c7bee8f_2402 = value_2402
                        _roots.scopes[-1].append(local_t2p_l69134_dc1c7bee8f_2402)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_2404 = "forwardRef"
                        value_2405 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2404,))
                        local_t2p_l69135_22dd878107_2405 = value_2405
                        _roots.scopes[-1].append(local_t2p_l69135_22dd878107_2405)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2407 = _Cell("")
                            _stmt_stack[-1].append(value_2407)
                            value_2408 = _Cell(1.0)
                            _stmt_stack[-1].append(value_2408)
                            value_2409 = _Cell("")
                            _stmt_stack[-1].append(value_2409)
                            value_2410 = _Cell(True)
                            _stmt_stack[-1].append(value_2410)
                            value_2411 = _Cell(True)
                            _stmt_stack[-1].append(value_2411)
                            value_2412 = local_t2p_l68981_4bb773bf63_226
                            value_2413 = _Cell(value_2412)
                            _stmt_stack[-1].append(value_2413)
                            def value_2414(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_090780a643c1.fn____npm_cache_packages_40d85676dee7ae0556_a73708d2fa(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_2415 = capture0.get()
                                    value_2416 = _Cell(value_2415)
                                    return value_2414(value_2416)
                                return _Function(unit_090780a643c1.fn____npm_cache_packages_40d85676dee7ae0556_a73708d2fa, invoke, clone, state._function_code(unit_090780a643c1.fn____npm_cache_packages_40d85676dee7ae0556_a73708d2fa), (state, capture0,))
                            value_2417 = _roots.keep(value_2414(value_2413))
                            value_2418 = _Cell(value_2417)
                            _stmt_stack[-1].append(value_2418)
                            value_2419 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_2407, value_2408, value_2409, value_2410, value_2411, value_2418)
                            _stmt_stack[-1].append(value_2419)
                            local_t2p_l69136_9d7970348d_2419 = value_2419
                            _roots.scopes[-1].append(local_t2p_l69136_9d7970348d_2419)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_2421 = local_t2p_l69134_dc1c7bee8f_2402
                            value_2422 = _storage._copy_722c8d56560652(value_2421, False)
                            _stmt_stack[-1].append(value_2422)
                            value_2423 = _Cell(value_2422)
                            _stmt_stack[-1].append(value_2423)
                            value_2424 = local_t2p_l69135_22dd878107_2405
                            value_2425 = _storage._copy_722c8d56560652(value_2424, False)
                            _stmt_stack[-1].append(value_2425)
                            value_2426 = _Cell(value_2425)
                            _stmt_stack[-1].append(value_2426)
                            value_2427 = local_t2p_l69136_9d7970348d_2419
                            value_2428 = _storage._copy_722c8d56560652(value_2427, False)
                            _stmt_stack[-1].append(value_2428)
                            value_2429 = _Cell(value_2428)
                            _stmt_stack[-1].append(value_2429)
                            value_2430 = _Cell(True)
                            _stmt_stack[-1].append(value_2430)
                            value_2431 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_2423, value_2426, value_2429, value_2430)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2432 = local_t2p_l69136_9d7970348d_2419
                        value_2433 = _storage._copy_722c8d56560652(value_2432, False)
                        _stmt_stack[-1].append(value_2433)
                        value_2434 = value_2433
                    value_2435 = _roots.keep(value_2434)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_2436 = local_t2p_l68955_a9aee73922_5
                        value_2437 = _Cell(value_2436)
                        _stmt_stack[-1].append(value_2437)
                        value_2438 = _Cell("exports")
                        _stmt_stack[-1].append(value_2438)
                        value_2439 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2437, value_2438)
                        _stmt_stack[-1].append(value_2439)
                        local_t2p_l69137_0dbe71e7b7_2439 = value_2439
                        _roots.scopes[-1].append(local_t2p_l69137_0dbe71e7b7_2439)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_2441 = "isValidElement"
                        value_2442 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2441,))
                        local_t2p_l69138_ae1dbc3efe_2442 = value_2442
                        _roots.scopes[-1].append(local_t2p_l69138_ae1dbc3efe_2442)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2444 = local_t2p_l68965_88f46ca4c1_82
                            value_2445 = _Cell(value_2444)
                            _stmt_stack[-1].append(value_2445)
                            value_2446 = _Cell("isValidElement")
                            _stmt_stack[-1].append(value_2446)
                            value_2447 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2445, value_2446)
                            _stmt_stack[-1].append(value_2447)
                            local_t2p_l69139_6f55ce8172_2447 = value_2447
                            _roots.scopes[-1].append(local_t2p_l69139_6f55ce8172_2447)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_2449 = local_t2p_l69137_0dbe71e7b7_2439
                            value_2450 = _storage._copy_722c8d56560652(value_2449, False)
                            _stmt_stack[-1].append(value_2450)
                            value_2451 = _Cell(value_2450)
                            _stmt_stack[-1].append(value_2451)
                            value_2452 = local_t2p_l69138_ae1dbc3efe_2442
                            value_2453 = _storage._copy_722c8d56560652(value_2452, False)
                            _stmt_stack[-1].append(value_2453)
                            value_2454 = _Cell(value_2453)
                            _stmt_stack[-1].append(value_2454)
                            value_2455 = local_t2p_l69139_6f55ce8172_2447
                            value_2456 = _storage._copy_722c8d56560652(value_2455, False)
                            _stmt_stack[-1].append(value_2456)
                            value_2457 = _Cell(value_2456)
                            _stmt_stack[-1].append(value_2457)
                            value_2458 = _Cell(True)
                            _stmt_stack[-1].append(value_2458)
                            value_2459 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_2451, value_2454, value_2457, value_2458)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2460 = local_t2p_l69139_6f55ce8172_2447
                        value_2461 = _storage._copy_722c8d56560652(value_2460, False)
                        _stmt_stack[-1].append(value_2461)
                        value_2462 = value_2461
                    value_2463 = _roots.keep(value_2462)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_2464 = local_t2p_l68955_a9aee73922_5
                        value_2465 = _Cell(value_2464)
                        _stmt_stack[-1].append(value_2465)
                        value_2466 = _Cell("exports")
                        _stmt_stack[-1].append(value_2466)
                        value_2467 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2465, value_2466)
                        _stmt_stack[-1].append(value_2467)
                        local_t2p_l69140_8d945f037b_2467 = value_2467
                        _roots.scopes[-1].append(local_t2p_l69140_8d945f037b_2467)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_2469 = "lazy"
                        value_2470 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2469,))
                        local_t2p_l69141_cba5cebb6e_2470 = value_2470
                        _roots.scopes[-1].append(local_t2p_l69141_cba5cebb6e_2470)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2472 = _Cell("")
                            _stmt_stack[-1].append(value_2472)
                            value_2473 = _Cell(1.0)
                            _stmt_stack[-1].append(value_2473)
                            value_2474 = _Cell("")
                            _stmt_stack[-1].append(value_2474)
                            value_2475 = _Cell(True)
                            _stmt_stack[-1].append(value_2475)
                            value_2476 = _Cell(True)
                            _stmt_stack[-1].append(value_2476)
                            value_2477 = local_t2p_l68984_e026473286_253
                            value_2478 = _Cell(value_2477)
                            _stmt_stack[-1].append(value_2478)
                            value_2479 = local_t2p_l68971_326a66f9a6_136
                            value_2480 = _Cell(value_2479)
                            _stmt_stack[-1].append(value_2480)
                            def value_2481(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_090780a643c1.fn____npm_cache_packages_40d85676dee7ae0556_e8717ffe34(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_2482 = capture0.get()
                                    value_2483 = _Cell(value_2482)
                                    value_2484 = capture1.get()
                                    value_2485 = _Cell(value_2484)
                                    return value_2481(value_2483, value_2485)
                                return _Function(unit_090780a643c1.fn____npm_cache_packages_40d85676dee7ae0556_e8717ffe34, invoke, clone, state._function_code(unit_090780a643c1.fn____npm_cache_packages_40d85676dee7ae0556_e8717ffe34), (state, capture0, capture1,))
                            value_2486 = _roots.keep(value_2481(value_2478, value_2480))
                            value_2487 = _Cell(value_2486)
                            _stmt_stack[-1].append(value_2487)
                            value_2488 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_2472, value_2473, value_2474, value_2475, value_2476, value_2487)
                            _stmt_stack[-1].append(value_2488)
                            local_t2p_l69142_6a5331eb2e_2488 = value_2488
                            _roots.scopes[-1].append(local_t2p_l69142_6a5331eb2e_2488)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_2490 = local_t2p_l69140_8d945f037b_2467
                            value_2491 = _storage._copy_722c8d56560652(value_2490, False)
                            _stmt_stack[-1].append(value_2491)
                            value_2492 = _Cell(value_2491)
                            _stmt_stack[-1].append(value_2492)
                            value_2493 = local_t2p_l69141_cba5cebb6e_2470
                            value_2494 = _storage._copy_722c8d56560652(value_2493, False)
                            _stmt_stack[-1].append(value_2494)
                            value_2495 = _Cell(value_2494)
                            _stmt_stack[-1].append(value_2495)
                            value_2496 = local_t2p_l69142_6a5331eb2e_2488
                            value_2497 = _storage._copy_722c8d56560652(value_2496, False)
                            _stmt_stack[-1].append(value_2497)
                            value_2498 = _Cell(value_2497)
                            _stmt_stack[-1].append(value_2498)
                            value_2499 = _Cell(True)
                            _stmt_stack[-1].append(value_2499)
                            value_2500 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_2492, value_2495, value_2498, value_2499)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2501 = local_t2p_l69142_6a5331eb2e_2488
                        value_2502 = _storage._copy_722c8d56560652(value_2501, False)
                        _stmt_stack[-1].append(value_2502)
                        value_2503 = value_2502
                    value_2504 = _roots.keep(value_2503)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_2505 = local_t2p_l68955_a9aee73922_5
                        value_2506 = _Cell(value_2505)
                        _stmt_stack[-1].append(value_2506)
                        value_2507 = _Cell("exports")
                        _stmt_stack[-1].append(value_2507)
                        value_2508 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2506, value_2507)
                        _stmt_stack[-1].append(value_2508)
                        local_t2p_l69143_a46335ae9c_2508 = value_2508
                        _roots.scopes[-1].append(local_t2p_l69143_a46335ae9c_2508)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_2510 = "memo"
                        value_2511 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2510,))
                        local_t2p_l69144_60296db928_2511 = value_2511
                        _roots.scopes[-1].append(local_t2p_l69144_60296db928_2511)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2513 = _Cell("")
                            _stmt_stack[-1].append(value_2513)
                            value_2514 = _Cell(2.0)
                            _stmt_stack[-1].append(value_2514)
                            value_2515 = _Cell("")
                            _stmt_stack[-1].append(value_2515)
                            value_2516 = _Cell(True)
                            _stmt_stack[-1].append(value_2516)
                            value_2517 = _Cell(True)
                            _stmt_stack[-1].append(value_2517)
                            value_2518 = local_t2p_l68983_c9a803ec48_244
                            value_2519 = _Cell(value_2518)
                            _stmt_stack[-1].append(value_2519)
                            def value_2520(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_4f305b13f833.fn____npm_cache_packages_40d85676dee7ae0556_ab8e74f68c(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_2521 = capture0.get()
                                    value_2522 = _Cell(value_2521)
                                    return value_2520(value_2522)
                                return _Function(unit_4f305b13f833.fn____npm_cache_packages_40d85676dee7ae0556_ab8e74f68c, invoke, clone, state._function_code(unit_4f305b13f833.fn____npm_cache_packages_40d85676dee7ae0556_ab8e74f68c), (state, capture0,))
                            value_2523 = _roots.keep(value_2520(value_2519))
                            value_2524 = _Cell(value_2523)
                            _stmt_stack[-1].append(value_2524)
                            value_2525 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_2513, value_2514, value_2515, value_2516, value_2517, value_2524)
                            _stmt_stack[-1].append(value_2525)
                            local_t2p_l69145_3581e5107a_2525 = value_2525
                            _roots.scopes[-1].append(local_t2p_l69145_3581e5107a_2525)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_2527 = local_t2p_l69143_a46335ae9c_2508
                            value_2528 = _storage._copy_722c8d56560652(value_2527, False)
                            _stmt_stack[-1].append(value_2528)
                            value_2529 = _Cell(value_2528)
                            _stmt_stack[-1].append(value_2529)
                            value_2530 = local_t2p_l69144_60296db928_2511
                            value_2531 = _storage._copy_722c8d56560652(value_2530, False)
                            _stmt_stack[-1].append(value_2531)
                            value_2532 = _Cell(value_2531)
                            _stmt_stack[-1].append(value_2532)
                            value_2533 = local_t2p_l69145_3581e5107a_2525
                            value_2534 = _storage._copy_722c8d56560652(value_2533, False)
                            _stmt_stack[-1].append(value_2534)
                            value_2535 = _Cell(value_2534)
                            _stmt_stack[-1].append(value_2535)
                            value_2536 = _Cell(True)
                            _stmt_stack[-1].append(value_2536)
                            value_2537 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_2529, value_2532, value_2535, value_2536)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2538 = local_t2p_l69145_3581e5107a_2525
                        value_2539 = _storage._copy_722c8d56560652(value_2538, False)
                        _stmt_stack[-1].append(value_2539)
                        value_2540 = value_2539
                    value_2541 = _roots.keep(value_2540)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_2542 = local_t2p_l68955_a9aee73922_5
                        value_2543 = _Cell(value_2542)
                        _stmt_stack[-1].append(value_2543)
                        value_2544 = _Cell("exports")
                        _stmt_stack[-1].append(value_2544)
                        value_2545 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2543, value_2544)
                        _stmt_stack[-1].append(value_2545)
                        local_t2p_l69146_db219447b9_2545 = value_2545
                        _roots.scopes[-1].append(local_t2p_l69146_db219447b9_2545)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_2547 = "startTransition"
                        value_2548 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2547,))
                        local_t2p_l69147_ff9b4d93d5_2548 = value_2548
                        _roots.scopes[-1].append(local_t2p_l69147_ff9b4d93d5_2548)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2550 = local_t2p_l68972_7a4ce6e35e_145
                            value_2551 = _Cell(value_2550)
                            _stmt_stack[-1].append(value_2551)
                            value_2552 = _Cell("startTransition")
                            _stmt_stack[-1].append(value_2552)
                            value_2553 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2551, value_2552)
                            _stmt_stack[-1].append(value_2553)
                            local_t2p_l69148_47dc2c0863_2553 = value_2553
                            _roots.scopes[-1].append(local_t2p_l69148_47dc2c0863_2553)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_2555 = local_t2p_l69146_db219447b9_2545
                            value_2556 = _storage._copy_722c8d56560652(value_2555, False)
                            _stmt_stack[-1].append(value_2556)
                            value_2557 = _Cell(value_2556)
                            _stmt_stack[-1].append(value_2557)
                            value_2558 = local_t2p_l69147_ff9b4d93d5_2548
                            value_2559 = _storage._copy_722c8d56560652(value_2558, False)
                            _stmt_stack[-1].append(value_2559)
                            value_2560 = _Cell(value_2559)
                            _stmt_stack[-1].append(value_2560)
                            value_2561 = local_t2p_l69148_47dc2c0863_2553
                            value_2562 = _storage._copy_722c8d56560652(value_2561, False)
                            _stmt_stack[-1].append(value_2562)
                            value_2563 = _Cell(value_2562)
                            _stmt_stack[-1].append(value_2563)
                            value_2564 = _Cell(True)
                            _stmt_stack[-1].append(value_2564)
                            value_2565 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_2557, value_2560, value_2563, value_2564)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2566 = local_t2p_l69148_47dc2c0863_2553
                        value_2567 = _storage._copy_722c8d56560652(value_2566, False)
                        _stmt_stack[-1].append(value_2567)
                        value_2568 = value_2567
                    value_2569 = _roots.keep(value_2568)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_2570 = local_t2p_l68955_a9aee73922_5
                        value_2571 = _Cell(value_2570)
                        _stmt_stack[-1].append(value_2571)
                        value_2572 = _Cell("exports")
                        _stmt_stack[-1].append(value_2572)
                        value_2573 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2571, value_2572)
                        _stmt_stack[-1].append(value_2573)
                        local_t2p_l69149_00fdfd5f2f_2573 = value_2573
                        _roots.scopes[-1].append(local_t2p_l69149_00fdfd5f2f_2573)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_2575 = "unstable_useCacheRefresh"
                        value_2576 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2575,))
                        local_t2p_l69150_29f01b4775_2576 = value_2576
                        _roots.scopes[-1].append(local_t2p_l69150_29f01b4775_2576)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2578 = _Cell("")
                            _stmt_stack[-1].append(value_2578)
                            value_2579 = _Cell(0.0)
                            _stmt_stack[-1].append(value_2579)
                            value_2580 = _Cell("")
                            _stmt_stack[-1].append(value_2580)
                            value_2581 = _Cell(True)
                            _stmt_stack[-1].append(value_2581)
                            value_2582 = _Cell(True)
                            _stmt_stack[-1].append(value_2582)
                            value_2583 = local_t2p_l68993_7091bc5e89_334
                            value_2584 = _Cell(value_2583)
                            _stmt_stack[-1].append(value_2584)
                            def value_2585(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_1dc316610b36.fn____npm_cache_packages_40d85676dee7ae0556_a93de91715(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_2586 = capture0.get()
                                    value_2587 = _Cell(value_2586)
                                    return value_2585(value_2587)
                                return _Function(unit_1dc316610b36.fn____npm_cache_packages_40d85676dee7ae0556_a93de91715, invoke, clone, state._function_code(unit_1dc316610b36.fn____npm_cache_packages_40d85676dee7ae0556_a93de91715), (state, capture0,))
                            value_2588 = _roots.keep(value_2585(value_2584))
                            value_2589 = _Cell(value_2588)
                            _stmt_stack[-1].append(value_2589)
                            value_2590 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_2578, value_2579, value_2580, value_2581, value_2582, value_2589)
                            _stmt_stack[-1].append(value_2590)
                            local_t2p_l69151_5d97295f93_2590 = value_2590
                            _roots.scopes[-1].append(local_t2p_l69151_5d97295f93_2590)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_2592 = local_t2p_l69149_00fdfd5f2f_2573
                            value_2593 = _storage._copy_722c8d56560652(value_2592, False)
                            _stmt_stack[-1].append(value_2593)
                            value_2594 = _Cell(value_2593)
                            _stmt_stack[-1].append(value_2594)
                            value_2595 = local_t2p_l69150_29f01b4775_2576
                            value_2596 = _storage._copy_722c8d56560652(value_2595, False)
                            _stmt_stack[-1].append(value_2596)
                            value_2597 = _Cell(value_2596)
                            _stmt_stack[-1].append(value_2597)
                            value_2598 = local_t2p_l69151_5d97295f93_2590
                            value_2599 = _storage._copy_722c8d56560652(value_2598, False)
                            _stmt_stack[-1].append(value_2599)
                            value_2600 = _Cell(value_2599)
                            _stmt_stack[-1].append(value_2600)
                            value_2601 = _Cell(True)
                            _stmt_stack[-1].append(value_2601)
                            value_2602 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_2594, value_2597, value_2600, value_2601)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2603 = local_t2p_l69151_5d97295f93_2590
                        value_2604 = _storage._copy_722c8d56560652(value_2603, False)
                        _stmt_stack[-1].append(value_2604)
                        value_2605 = value_2604
                    value_2606 = _roots.keep(value_2605)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_2607 = local_t2p_l68955_a9aee73922_5
                        value_2608 = _Cell(value_2607)
                        _stmt_stack[-1].append(value_2608)
                        value_2609 = _Cell("exports")
                        _stmt_stack[-1].append(value_2609)
                        value_2610 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2608, value_2609)
                        _stmt_stack[-1].append(value_2610)
                        local_t2p_l69152_a62a6f04f2_2610 = value_2610
                        _roots.scopes[-1].append(local_t2p_l69152_a62a6f04f2_2610)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_2612 = "use"
                        value_2613 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2612,))
                        local_t2p_l69153_37eeb5a0df_2613 = value_2613
                        _roots.scopes[-1].append(local_t2p_l69153_37eeb5a0df_2613)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2615 = _Cell("")
                            _stmt_stack[-1].append(value_2615)
                            value_2616 = _Cell(1.0)
                            _stmt_stack[-1].append(value_2616)
                            value_2617 = _Cell("")
                            _stmt_stack[-1].append(value_2617)
                            value_2618 = _Cell(True)
                            _stmt_stack[-1].append(value_2618)
                            value_2619 = _Cell(True)
                            _stmt_stack[-1].append(value_2619)
                            value_2620 = local_t2p_l68993_7091bc5e89_334
                            value_2621 = _Cell(value_2620)
                            _stmt_stack[-1].append(value_2621)
                            def value_2622(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return fn____npm_cache_packages_40d85676dee7ae0556_e5c2bf8251(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_2623 = capture0.get()
                                    value_2624 = _Cell(value_2623)
                                    return value_2622(value_2624)
                                return _Function(fn____npm_cache_packages_40d85676dee7ae0556_e5c2bf8251, invoke, clone, state._function_code(fn____npm_cache_packages_40d85676dee7ae0556_e5c2bf8251), (state, capture0,))
                            value_2625 = _roots.keep(value_2622(value_2621))
                            value_2626 = _Cell(value_2625)
                            _stmt_stack[-1].append(value_2626)
                            value_2627 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_2615, value_2616, value_2617, value_2618, value_2619, value_2626)
                            _stmt_stack[-1].append(value_2627)
                            local_t2p_l69154_5d82757cca_2627 = value_2627
                            _roots.scopes[-1].append(local_t2p_l69154_5d82757cca_2627)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_2629 = local_t2p_l69152_a62a6f04f2_2610
                            value_2630 = _storage._copy_722c8d56560652(value_2629, False)
                            _stmt_stack[-1].append(value_2630)
                            value_2631 = _Cell(value_2630)
                            _stmt_stack[-1].append(value_2631)
                            value_2632 = local_t2p_l69153_37eeb5a0df_2613
                            value_2633 = _storage._copy_722c8d56560652(value_2632, False)
                            _stmt_stack[-1].append(value_2633)
                            value_2634 = _Cell(value_2633)
                            _stmt_stack[-1].append(value_2634)
                            value_2635 = local_t2p_l69154_5d82757cca_2627
                            value_2636 = _storage._copy_722c8d56560652(value_2635, False)
                            _stmt_stack[-1].append(value_2636)
                            value_2637 = _Cell(value_2636)
                            _stmt_stack[-1].append(value_2637)
                            value_2638 = _Cell(True)
                            _stmt_stack[-1].append(value_2638)
                            value_2639 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_2631, value_2634, value_2637, value_2638)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2640 = local_t2p_l69154_5d82757cca_2627
                        value_2641 = _storage._copy_722c8d56560652(value_2640, False)
                        _stmt_stack[-1].append(value_2641)
                        value_2642 = value_2641
                    value_2643 = _roots.keep(value_2642)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_2644 = local_t2p_l68955_a9aee73922_5
                        value_2645 = _Cell(value_2644)
                        _stmt_stack[-1].append(value_2645)
                        value_2646 = _Cell("exports")
                        _stmt_stack[-1].append(value_2646)
                        value_2647 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2645, value_2646)
                        _stmt_stack[-1].append(value_2647)
                        local_t2p_l69155_3b3b1e096d_2647 = value_2647
                        _roots.scopes[-1].append(local_t2p_l69155_3b3b1e096d_2647)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_2649 = "useActionState"
                        value_2650 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2649,))
                        local_t2p_l69156_3bc73f1d32_2650 = value_2650
                        _roots.scopes[-1].append(local_t2p_l69156_3bc73f1d32_2650)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2652 = _Cell("")
                            _stmt_stack[-1].append(value_2652)
                            value_2653 = _Cell(3.0)
                            _stmt_stack[-1].append(value_2653)
                            value_2654 = _Cell("")
                            _stmt_stack[-1].append(value_2654)
                            value_2655 = _Cell(True)
                            _stmt_stack[-1].append(value_2655)
                            value_2656 = _Cell(True)
                            _stmt_stack[-1].append(value_2656)
                            value_2657 = local_t2p_l68993_7091bc5e89_334
                            value_2658 = _Cell(value_2657)
                            _stmt_stack[-1].append(value_2658)
                            def value_2659(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_1dc316610b36.fn____npm_cache_packages_40d85676dee7ae0556_09a2bd3700(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_2660 = capture0.get()
                                    value_2661 = _Cell(value_2660)
                                    return value_2659(value_2661)
                                return _Function(unit_1dc316610b36.fn____npm_cache_packages_40d85676dee7ae0556_09a2bd3700, invoke, clone, state._function_code(unit_1dc316610b36.fn____npm_cache_packages_40d85676dee7ae0556_09a2bd3700), (state, capture0,))
                            value_2662 = _roots.keep(value_2659(value_2658))
                            value_2663 = _Cell(value_2662)
                            _stmt_stack[-1].append(value_2663)
                            value_2664 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_2652, value_2653, value_2654, value_2655, value_2656, value_2663)
                            _stmt_stack[-1].append(value_2664)
                            local_t2p_l69157_99442a187f_2664 = value_2664
                            _roots.scopes[-1].append(local_t2p_l69157_99442a187f_2664)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_2666 = local_t2p_l69155_3b3b1e096d_2647
                            value_2667 = _storage._copy_722c8d56560652(value_2666, False)
                            _stmt_stack[-1].append(value_2667)
                            value_2668 = _Cell(value_2667)
                            _stmt_stack[-1].append(value_2668)
                            value_2669 = local_t2p_l69156_3bc73f1d32_2650
                            value_2670 = _storage._copy_722c8d56560652(value_2669, False)
                            _stmt_stack[-1].append(value_2670)
                            value_2671 = _Cell(value_2670)
                            _stmt_stack[-1].append(value_2671)
                            value_2672 = local_t2p_l69157_99442a187f_2664
                            value_2673 = _storage._copy_722c8d56560652(value_2672, False)
                            _stmt_stack[-1].append(value_2673)
                            value_2674 = _Cell(value_2673)
                            _stmt_stack[-1].append(value_2674)
                            value_2675 = _Cell(True)
                            _stmt_stack[-1].append(value_2675)
                            value_2676 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_2668, value_2671, value_2674, value_2675)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2677 = local_t2p_l69157_99442a187f_2664
                        value_2678 = _storage._copy_722c8d56560652(value_2677, False)
                        _stmt_stack[-1].append(value_2678)
                        value_2679 = value_2678
                    value_2680 = _roots.keep(value_2679)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_2681 = local_t2p_l68955_a9aee73922_5
                        value_2682 = _Cell(value_2681)
                        _stmt_stack[-1].append(value_2682)
                        value_2683 = _Cell("exports")
                        _stmt_stack[-1].append(value_2683)
                        value_2684 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2682, value_2683)
                        _stmt_stack[-1].append(value_2684)
                        local_t2p_l69158_802efc63ab_2684 = value_2684
                        _roots.scopes[-1].append(local_t2p_l69158_802efc63ab_2684)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_2686 = "useCallback"
                        value_2687 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2686,))
                        local_t2p_l69159_513abc616b_2687 = value_2687
                        _roots.scopes[-1].append(local_t2p_l69159_513abc616b_2687)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2689 = _Cell("")
                            _stmt_stack[-1].append(value_2689)
                            value_2690 = _Cell(2.0)
                            _stmt_stack[-1].append(value_2690)
                            value_2691 = _Cell("")
                            _stmt_stack[-1].append(value_2691)
                            value_2692 = _Cell(True)
                            _stmt_stack[-1].append(value_2692)
                            value_2693 = _Cell(True)
                            _stmt_stack[-1].append(value_2693)
                            value_2694 = local_t2p_l68993_7091bc5e89_334
                            value_2695 = _Cell(value_2694)
                            _stmt_stack[-1].append(value_2695)
                            def value_2696(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_1034c6c2af5e.fn____npm_cache_packages_40d85676dee7ae0556_ed0215d348(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_2697 = capture0.get()
                                    value_2698 = _Cell(value_2697)
                                    return value_2696(value_2698)
                                return _Function(unit_1034c6c2af5e.fn____npm_cache_packages_40d85676dee7ae0556_ed0215d348, invoke, clone, state._function_code(unit_1034c6c2af5e.fn____npm_cache_packages_40d85676dee7ae0556_ed0215d348), (state, capture0,))
                            value_2699 = _roots.keep(value_2696(value_2695))
                            value_2700 = _Cell(value_2699)
                            _stmt_stack[-1].append(value_2700)
                            value_2701 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_2689, value_2690, value_2691, value_2692, value_2693, value_2700)
                            _stmt_stack[-1].append(value_2701)
                            local_t2p_l69160_3d577b6710_2701 = value_2701
                            _roots.scopes[-1].append(local_t2p_l69160_3d577b6710_2701)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_2703 = local_t2p_l69158_802efc63ab_2684
                            value_2704 = _storage._copy_722c8d56560652(value_2703, False)
                            _stmt_stack[-1].append(value_2704)
                            value_2705 = _Cell(value_2704)
                            _stmt_stack[-1].append(value_2705)
                            value_2706 = local_t2p_l69159_513abc616b_2687
                            value_2707 = _storage._copy_722c8d56560652(value_2706, False)
                            _stmt_stack[-1].append(value_2707)
                            value_2708 = _Cell(value_2707)
                            _stmt_stack[-1].append(value_2708)
                            value_2709 = local_t2p_l69160_3d577b6710_2701
                            value_2710 = _storage._copy_722c8d56560652(value_2709, False)
                            _stmt_stack[-1].append(value_2710)
                            value_2711 = _Cell(value_2710)
                            _stmt_stack[-1].append(value_2711)
                            value_2712 = _Cell(True)
                            _stmt_stack[-1].append(value_2712)
                            value_2713 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_2705, value_2708, value_2711, value_2712)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2714 = local_t2p_l69160_3d577b6710_2701
                        value_2715 = _storage._copy_722c8d56560652(value_2714, False)
                        _stmt_stack[-1].append(value_2715)
                        value_2716 = value_2715
                    value_2717 = _roots.keep(value_2716)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_2718 = local_t2p_l68955_a9aee73922_5
                        value_2719 = _Cell(value_2718)
                        _stmt_stack[-1].append(value_2719)
                        value_2720 = _Cell("exports")
                        _stmt_stack[-1].append(value_2720)
                        value_2721 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2719, value_2720)
                        _stmt_stack[-1].append(value_2721)
                        local_t2p_l69161_80e239a83a_2721 = value_2721
                        _roots.scopes[-1].append(local_t2p_l69161_80e239a83a_2721)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_2723 = "useContext"
                        value_2724 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2723,))
                        local_t2p_l69162_f07b812f4e_2724 = value_2724
                        _roots.scopes[-1].append(local_t2p_l69162_f07b812f4e_2724)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2726 = _Cell("")
                            _stmt_stack[-1].append(value_2726)
                            value_2727 = _Cell(1.0)
                            _stmt_stack[-1].append(value_2727)
                            value_2728 = _Cell("")
                            _stmt_stack[-1].append(value_2728)
                            value_2729 = _Cell(True)
                            _stmt_stack[-1].append(value_2729)
                            value_2730 = _Cell(True)
                            _stmt_stack[-1].append(value_2730)
                            value_2731 = local_t2p_l68993_7091bc5e89_334
                            value_2732 = _Cell(value_2731)
                            _stmt_stack[-1].append(value_2732)
                            def value_2733(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_737c6804da56.fn____npm_cache_packages_40d85676dee7ae0556_1767d4c24a(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_2734 = capture0.get()
                                    value_2735 = _Cell(value_2734)
                                    return value_2733(value_2735)
                                return _Function(unit_737c6804da56.fn____npm_cache_packages_40d85676dee7ae0556_1767d4c24a, invoke, clone, state._function_code(unit_737c6804da56.fn____npm_cache_packages_40d85676dee7ae0556_1767d4c24a), (state, capture0,))
                            value_2736 = _roots.keep(value_2733(value_2732))
                            value_2737 = _Cell(value_2736)
                            _stmt_stack[-1].append(value_2737)
                            value_2738 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_2726, value_2727, value_2728, value_2729, value_2730, value_2737)
                            _stmt_stack[-1].append(value_2738)
                            local_t2p_l69163_1f8e17bb20_2738 = value_2738
                            _roots.scopes[-1].append(local_t2p_l69163_1f8e17bb20_2738)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_2740 = local_t2p_l69161_80e239a83a_2721
                            value_2741 = _storage._copy_722c8d56560652(value_2740, False)
                            _stmt_stack[-1].append(value_2741)
                            value_2742 = _Cell(value_2741)
                            _stmt_stack[-1].append(value_2742)
                            value_2743 = local_t2p_l69162_f07b812f4e_2724
                            value_2744 = _storage._copy_722c8d56560652(value_2743, False)
                            _stmt_stack[-1].append(value_2744)
                            value_2745 = _Cell(value_2744)
                            _stmt_stack[-1].append(value_2745)
                            value_2746 = local_t2p_l69163_1f8e17bb20_2738
                            value_2747 = _storage._copy_722c8d56560652(value_2746, False)
                            _stmt_stack[-1].append(value_2747)
                            value_2748 = _Cell(value_2747)
                            _stmt_stack[-1].append(value_2748)
                            value_2749 = _Cell(True)
                            _stmt_stack[-1].append(value_2749)
                            value_2750 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_2742, value_2745, value_2748, value_2749)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2751 = local_t2p_l69163_1f8e17bb20_2738
                        value_2752 = _storage._copy_722c8d56560652(value_2751, False)
                        _stmt_stack[-1].append(value_2752)
                        value_2753 = value_2752
                    value_2754 = _roots.keep(value_2753)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_2755 = local_t2p_l68955_a9aee73922_5
                        value_2756 = _Cell(value_2755)
                        _stmt_stack[-1].append(value_2756)
                        value_2757 = _Cell("exports")
                        _stmt_stack[-1].append(value_2757)
                        value_2758 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2756, value_2757)
                        _stmt_stack[-1].append(value_2758)
                        local_t2p_l69164_b90ced1dda_2758 = value_2758
                        _roots.scopes[-1].append(local_t2p_l69164_b90ced1dda_2758)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_2760 = "useDebugValue"
                        value_2761 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2760,))
                        local_t2p_l69165_6b8054085f_2761 = value_2761
                        _roots.scopes[-1].append(local_t2p_l69165_6b8054085f_2761)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2763 = _Cell("")
                            _stmt_stack[-1].append(value_2763)
                            value_2764 = _Cell(0.0)
                            _stmt_stack[-1].append(value_2764)
                            value_2765 = _Cell("")
                            _stmt_stack[-1].append(value_2765)
                            value_2766 = _Cell(True)
                            _stmt_stack[-1].append(value_2766)
                            value_2767 = _Cell(True)
                            _stmt_stack[-1].append(value_2767)
                            def value_2768():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_fcb90359f6bd.fn____npm_cache_packages_40d85676dee7ae0556_2f4d81af5b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_2768()
                                return _Function(unit_fcb90359f6bd.fn____npm_cache_packages_40d85676dee7ae0556_2f4d81af5b, invoke, clone, state._function_code(unit_fcb90359f6bd.fn____npm_cache_packages_40d85676dee7ae0556_2f4d81af5b), (state, ))
                            value_2769 = _roots.keep(value_2768())
                            value_2770 = _Cell(value_2769)
                            _stmt_stack[-1].append(value_2770)
                            value_2771 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_2763, value_2764, value_2765, value_2766, value_2767, value_2770)
                            _stmt_stack[-1].append(value_2771)
                            local_t2p_l69166_51c32833ca_2771 = value_2771
                            _roots.scopes[-1].append(local_t2p_l69166_51c32833ca_2771)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_2773 = local_t2p_l69164_b90ced1dda_2758
                            value_2774 = _storage._copy_722c8d56560652(value_2773, False)
                            _stmt_stack[-1].append(value_2774)
                            value_2775 = _Cell(value_2774)
                            _stmt_stack[-1].append(value_2775)
                            value_2776 = local_t2p_l69165_6b8054085f_2761
                            value_2777 = _storage._copy_722c8d56560652(value_2776, False)
                            _stmt_stack[-1].append(value_2777)
                            value_2778 = _Cell(value_2777)
                            _stmt_stack[-1].append(value_2778)
                            value_2779 = local_t2p_l69166_51c32833ca_2771
                            value_2780 = _storage._copy_722c8d56560652(value_2779, False)
                            _stmt_stack[-1].append(value_2780)
                            value_2781 = _Cell(value_2780)
                            _stmt_stack[-1].append(value_2781)
                            value_2782 = _Cell(True)
                            _stmt_stack[-1].append(value_2782)
                            value_2783 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_2775, value_2778, value_2781, value_2782)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2784 = local_t2p_l69166_51c32833ca_2771
                        value_2785 = _storage._copy_722c8d56560652(value_2784, False)
                        _stmt_stack[-1].append(value_2785)
                        value_2786 = value_2785
                    value_2787 = _roots.keep(value_2786)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_2788 = local_t2p_l68955_a9aee73922_5
                        value_2789 = _Cell(value_2788)
                        _stmt_stack[-1].append(value_2789)
                        value_2790 = _Cell("exports")
                        _stmt_stack[-1].append(value_2790)
                        value_2791 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2789, value_2790)
                        _stmt_stack[-1].append(value_2791)
                        local_t2p_l69167_3863fdd1d2_2791 = value_2791
                        _roots.scopes[-1].append(local_t2p_l69167_3863fdd1d2_2791)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_2793 = "useDeferredValue"
                        value_2794 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2793,))
                        local_t2p_l69168_bb26f546c5_2794 = value_2794
                        _roots.scopes[-1].append(local_t2p_l69168_bb26f546c5_2794)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2796 = _Cell("")
                            _stmt_stack[-1].append(value_2796)
                            value_2797 = _Cell(2.0)
                            _stmt_stack[-1].append(value_2797)
                            value_2798 = _Cell("")
                            _stmt_stack[-1].append(value_2798)
                            value_2799 = _Cell(True)
                            _stmt_stack[-1].append(value_2799)
                            value_2800 = _Cell(True)
                            _stmt_stack[-1].append(value_2800)
                            value_2801 = local_t2p_l68993_7091bc5e89_334
                            value_2802 = _Cell(value_2801)
                            _stmt_stack[-1].append(value_2802)
                            def value_2803(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_1034c6c2af5e.fn____npm_cache_packages_40d85676dee7ae0556_b80eeb84b4(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_2804 = capture0.get()
                                    value_2805 = _Cell(value_2804)
                                    return value_2803(value_2805)
                                return _Function(unit_1034c6c2af5e.fn____npm_cache_packages_40d85676dee7ae0556_b80eeb84b4, invoke, clone, state._function_code(unit_1034c6c2af5e.fn____npm_cache_packages_40d85676dee7ae0556_b80eeb84b4), (state, capture0,))
                            value_2806 = _roots.keep(value_2803(value_2802))
                            value_2807 = _Cell(value_2806)
                            _stmt_stack[-1].append(value_2807)
                            value_2808 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_2796, value_2797, value_2798, value_2799, value_2800, value_2807)
                            _stmt_stack[-1].append(value_2808)
                            local_t2p_l69169_e12ce3052d_2808 = value_2808
                            _roots.scopes[-1].append(local_t2p_l69169_e12ce3052d_2808)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_2810 = local_t2p_l69167_3863fdd1d2_2791
                            value_2811 = _storage._copy_722c8d56560652(value_2810, False)
                            _stmt_stack[-1].append(value_2811)
                            value_2812 = _Cell(value_2811)
                            _stmt_stack[-1].append(value_2812)
                            value_2813 = local_t2p_l69168_bb26f546c5_2794
                            value_2814 = _storage._copy_722c8d56560652(value_2813, False)
                            _stmt_stack[-1].append(value_2814)
                            value_2815 = _Cell(value_2814)
                            _stmt_stack[-1].append(value_2815)
                            value_2816 = local_t2p_l69169_e12ce3052d_2808
                            value_2817 = _storage._copy_722c8d56560652(value_2816, False)
                            _stmt_stack[-1].append(value_2817)
                            value_2818 = _Cell(value_2817)
                            _stmt_stack[-1].append(value_2818)
                            value_2819 = _Cell(True)
                            _stmt_stack[-1].append(value_2819)
                            value_2820 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_2812, value_2815, value_2818, value_2819)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2821 = local_t2p_l69169_e12ce3052d_2808
                        value_2822 = _storage._copy_722c8d56560652(value_2821, False)
                        _stmt_stack[-1].append(value_2822)
                        value_2823 = value_2822
                    value_2824 = _roots.keep(value_2823)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_2825 = local_t2p_l68955_a9aee73922_5
                        value_2826 = _Cell(value_2825)
                        _stmt_stack[-1].append(value_2826)
                        value_2827 = _Cell("exports")
                        _stmt_stack[-1].append(value_2827)
                        value_2828 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2826, value_2827)
                        _stmt_stack[-1].append(value_2828)
                        local_t2p_l69170_046aa00a43_2828 = value_2828
                        _roots.scopes[-1].append(local_t2p_l69170_046aa00a43_2828)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_2830 = "useEffect"
                        value_2831 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2830,))
                        local_t2p_l69171_a1fdd8f90b_2831 = value_2831
                        _roots.scopes[-1].append(local_t2p_l69171_a1fdd8f90b_2831)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2833 = _Cell("")
                            _stmt_stack[-1].append(value_2833)
                            value_2834 = _Cell(2.0)
                            _stmt_stack[-1].append(value_2834)
                            value_2835 = _Cell("")
                            _stmt_stack[-1].append(value_2835)
                            value_2836 = _Cell(True)
                            _stmt_stack[-1].append(value_2836)
                            value_2837 = _Cell(True)
                            _stmt_stack[-1].append(value_2837)
                            value_2838 = local_t2p_l68993_7091bc5e89_334
                            value_2839 = _Cell(value_2838)
                            _stmt_stack[-1].append(value_2839)
                            def value_2840(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_1034c6c2af5e.fn____npm_cache_packages_40d85676dee7ae0556_1bcc86950e(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_2841 = capture0.get()
                                    value_2842 = _Cell(value_2841)
                                    return value_2840(value_2842)
                                return _Function(unit_1034c6c2af5e.fn____npm_cache_packages_40d85676dee7ae0556_1bcc86950e, invoke, clone, state._function_code(unit_1034c6c2af5e.fn____npm_cache_packages_40d85676dee7ae0556_1bcc86950e), (state, capture0,))
                            value_2843 = _roots.keep(value_2840(value_2839))
                            value_2844 = _Cell(value_2843)
                            _stmt_stack[-1].append(value_2844)
                            value_2845 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_2833, value_2834, value_2835, value_2836, value_2837, value_2844)
                            _stmt_stack[-1].append(value_2845)
                            local_t2p_l69172_ee863ed07e_2845 = value_2845
                            _roots.scopes[-1].append(local_t2p_l69172_ee863ed07e_2845)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_2847 = local_t2p_l69170_046aa00a43_2828
                            value_2848 = _storage._copy_722c8d56560652(value_2847, False)
                            _stmt_stack[-1].append(value_2848)
                            value_2849 = _Cell(value_2848)
                            _stmt_stack[-1].append(value_2849)
                            value_2850 = local_t2p_l69171_a1fdd8f90b_2831
                            value_2851 = _storage._copy_722c8d56560652(value_2850, False)
                            _stmt_stack[-1].append(value_2851)
                            value_2852 = _Cell(value_2851)
                            _stmt_stack[-1].append(value_2852)
                            value_2853 = local_t2p_l69172_ee863ed07e_2845
                            value_2854 = _storage._copy_722c8d56560652(value_2853, False)
                            _stmt_stack[-1].append(value_2854)
                            value_2855 = _Cell(value_2854)
                            _stmt_stack[-1].append(value_2855)
                            value_2856 = _Cell(True)
                            _stmt_stack[-1].append(value_2856)
                            value_2857 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_2849, value_2852, value_2855, value_2856)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2858 = local_t2p_l69172_ee863ed07e_2845
                        value_2859 = _storage._copy_722c8d56560652(value_2858, False)
                        _stmt_stack[-1].append(value_2859)
                        value_2860 = value_2859
                    value_2861 = _roots.keep(value_2860)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_2862 = local_t2p_l68955_a9aee73922_5
                        value_2863 = _Cell(value_2862)
                        _stmt_stack[-1].append(value_2863)
                        value_2864 = _Cell("exports")
                        _stmt_stack[-1].append(value_2864)
                        value_2865 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2863, value_2864)
                        _stmt_stack[-1].append(value_2865)
                        local_t2p_l69173_5e1858b2d9_2865 = value_2865
                        _roots.scopes[-1].append(local_t2p_l69173_5e1858b2d9_2865)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_2867 = "useEffectEvent"
                        value_2868 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2867,))
                        local_t2p_l69174_f791d7f744_2868 = value_2868
                        _roots.scopes[-1].append(local_t2p_l69174_f791d7f744_2868)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2870 = _Cell("")
                            _stmt_stack[-1].append(value_2870)
                            value_2871 = _Cell(1.0)
                            _stmt_stack[-1].append(value_2871)
                            value_2872 = _Cell("")
                            _stmt_stack[-1].append(value_2872)
                            value_2873 = _Cell(True)
                            _stmt_stack[-1].append(value_2873)
                            value_2874 = _Cell(True)
                            _stmt_stack[-1].append(value_2874)
                            value_2875 = local_t2p_l68993_7091bc5e89_334
                            value_2876 = _Cell(value_2875)
                            _stmt_stack[-1].append(value_2876)
                            def value_2877(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_b09022755016.fn____npm_cache_packages_40d85676dee7ae0556_e83da954a1(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_2878 = capture0.get()
                                    value_2879 = _Cell(value_2878)
                                    return value_2877(value_2879)
                                return _Function(unit_b09022755016.fn____npm_cache_packages_40d85676dee7ae0556_e83da954a1, invoke, clone, state._function_code(unit_b09022755016.fn____npm_cache_packages_40d85676dee7ae0556_e83da954a1), (state, capture0,))
                            value_2880 = _roots.keep(value_2877(value_2876))
                            value_2881 = _Cell(value_2880)
                            _stmt_stack[-1].append(value_2881)
                            value_2882 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_2870, value_2871, value_2872, value_2873, value_2874, value_2881)
                            _stmt_stack[-1].append(value_2882)
                            local_t2p_l69175_2ace693e32_2882 = value_2882
                            _roots.scopes[-1].append(local_t2p_l69175_2ace693e32_2882)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_2884 = local_t2p_l69173_5e1858b2d9_2865
                            value_2885 = _storage._copy_722c8d56560652(value_2884, False)
                            _stmt_stack[-1].append(value_2885)
                            value_2886 = _Cell(value_2885)
                            _stmt_stack[-1].append(value_2886)
                            value_2887 = local_t2p_l69174_f791d7f744_2868
                            value_2888 = _storage._copy_722c8d56560652(value_2887, False)
                            _stmt_stack[-1].append(value_2888)
                            value_2889 = _Cell(value_2888)
                            _stmt_stack[-1].append(value_2889)
                            value_2890 = local_t2p_l69175_2ace693e32_2882
                            value_2891 = _storage._copy_722c8d56560652(value_2890, False)
                            _stmt_stack[-1].append(value_2891)
                            value_2892 = _Cell(value_2891)
                            _stmt_stack[-1].append(value_2892)
                            value_2893 = _Cell(True)
                            _stmt_stack[-1].append(value_2893)
                            value_2894 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_2886, value_2889, value_2892, value_2893)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2895 = local_t2p_l69175_2ace693e32_2882
                        value_2896 = _storage._copy_722c8d56560652(value_2895, False)
                        _stmt_stack[-1].append(value_2896)
                        value_2897 = value_2896
                    value_2898 = _roots.keep(value_2897)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_2899 = local_t2p_l68955_a9aee73922_5
                        value_2900 = _Cell(value_2899)
                        _stmt_stack[-1].append(value_2900)
                        value_2901 = _Cell("exports")
                        _stmt_stack[-1].append(value_2901)
                        value_2902 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2900, value_2901)
                        _stmt_stack[-1].append(value_2902)
                        local_t2p_l69176_548c5dc6bd_2902 = value_2902
                        _roots.scopes[-1].append(local_t2p_l69176_548c5dc6bd_2902)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_2904 = "useId"
                        value_2905 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2904,))
                        local_t2p_l69177_1814b82584_2905 = value_2905
                        _roots.scopes[-1].append(local_t2p_l69177_1814b82584_2905)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2907 = _Cell("")
                            _stmt_stack[-1].append(value_2907)
                            value_2908 = _Cell(0.0)
                            _stmt_stack[-1].append(value_2908)
                            value_2909 = _Cell("")
                            _stmt_stack[-1].append(value_2909)
                            value_2910 = _Cell(True)
                            _stmt_stack[-1].append(value_2910)
                            value_2911 = _Cell(True)
                            _stmt_stack[-1].append(value_2911)
                            value_2912 = local_t2p_l68993_7091bc5e89_334
                            value_2913 = _Cell(value_2912)
                            _stmt_stack[-1].append(value_2913)
                            def value_2914(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_1dc316610b36.fn____npm_cache_packages_40d85676dee7ae0556_45a1793ee1(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_2915 = capture0.get()
                                    value_2916 = _Cell(value_2915)
                                    return value_2914(value_2916)
                                return _Function(unit_1dc316610b36.fn____npm_cache_packages_40d85676dee7ae0556_45a1793ee1, invoke, clone, state._function_code(unit_1dc316610b36.fn____npm_cache_packages_40d85676dee7ae0556_45a1793ee1), (state, capture0,))
                            value_2917 = _roots.keep(value_2914(value_2913))
                            value_2918 = _Cell(value_2917)
                            _stmt_stack[-1].append(value_2918)
                            value_2919 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_2907, value_2908, value_2909, value_2910, value_2911, value_2918)
                            _stmt_stack[-1].append(value_2919)
                            local_t2p_l69178_3293496b36_2919 = value_2919
                            _roots.scopes[-1].append(local_t2p_l69178_3293496b36_2919)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_2921 = local_t2p_l69176_548c5dc6bd_2902
                            value_2922 = _storage._copy_722c8d56560652(value_2921, False)
                            _stmt_stack[-1].append(value_2922)
                            value_2923 = _Cell(value_2922)
                            _stmt_stack[-1].append(value_2923)
                            value_2924 = local_t2p_l69177_1814b82584_2905
                            value_2925 = _storage._copy_722c8d56560652(value_2924, False)
                            _stmt_stack[-1].append(value_2925)
                            value_2926 = _Cell(value_2925)
                            _stmt_stack[-1].append(value_2926)
                            value_2927 = local_t2p_l69178_3293496b36_2919
                            value_2928 = _storage._copy_722c8d56560652(value_2927, False)
                            _stmt_stack[-1].append(value_2928)
                            value_2929 = _Cell(value_2928)
                            _stmt_stack[-1].append(value_2929)
                            value_2930 = _Cell(True)
                            _stmt_stack[-1].append(value_2930)
                            value_2931 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_2923, value_2926, value_2929, value_2930)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2932 = local_t2p_l69178_3293496b36_2919
                        value_2933 = _storage._copy_722c8d56560652(value_2932, False)
                        _stmt_stack[-1].append(value_2933)
                        value_2934 = value_2933
                    value_2935 = _roots.keep(value_2934)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_2936 = local_t2p_l68955_a9aee73922_5
                        value_2937 = _Cell(value_2936)
                        _stmt_stack[-1].append(value_2937)
                        value_2938 = _Cell("exports")
                        _stmt_stack[-1].append(value_2938)
                        value_2939 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2937, value_2938)
                        _stmt_stack[-1].append(value_2939)
                        local_t2p_l69179_69e5b70948_2939 = value_2939
                        _roots.scopes[-1].append(local_t2p_l69179_69e5b70948_2939)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_2941 = "useImperativeHandle"
                        value_2942 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2941,))
                        local_t2p_l69180_67252847c4_2942 = value_2942
                        _roots.scopes[-1].append(local_t2p_l69180_67252847c4_2942)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2944 = _Cell("")
                            _stmt_stack[-1].append(value_2944)
                            value_2945 = _Cell(3.0)
                            _stmt_stack[-1].append(value_2945)
                            value_2946 = _Cell("")
                            _stmt_stack[-1].append(value_2946)
                            value_2947 = _Cell(True)
                            _stmt_stack[-1].append(value_2947)
                            value_2948 = _Cell(True)
                            _stmt_stack[-1].append(value_2948)
                            value_2949 = local_t2p_l68993_7091bc5e89_334
                            value_2950 = _Cell(value_2949)
                            _stmt_stack[-1].append(value_2950)
                            def value_2951(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_3a0f796b655e.fn____npm_cache_packages_40d85676dee7ae0556_19b1514201(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_2952 = capture0.get()
                                    value_2953 = _Cell(value_2952)
                                    return value_2951(value_2953)
                                return _Function(unit_3a0f796b655e.fn____npm_cache_packages_40d85676dee7ae0556_19b1514201, invoke, clone, state._function_code(unit_3a0f796b655e.fn____npm_cache_packages_40d85676dee7ae0556_19b1514201), (state, capture0,))
                            value_2954 = _roots.keep(value_2951(value_2950))
                            value_2955 = _Cell(value_2954)
                            _stmt_stack[-1].append(value_2955)
                            value_2956 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_2944, value_2945, value_2946, value_2947, value_2948, value_2955)
                            _stmt_stack[-1].append(value_2956)
                            local_t2p_l69181_76ed8fb3b5_2956 = value_2956
                            _roots.scopes[-1].append(local_t2p_l69181_76ed8fb3b5_2956)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_2958 = local_t2p_l69179_69e5b70948_2939
                            value_2959 = _storage._copy_722c8d56560652(value_2958, False)
                            _stmt_stack[-1].append(value_2959)
                            value_2960 = _Cell(value_2959)
                            _stmt_stack[-1].append(value_2960)
                            value_2961 = local_t2p_l69180_67252847c4_2942
                            value_2962 = _storage._copy_722c8d56560652(value_2961, False)
                            _stmt_stack[-1].append(value_2962)
                            value_2963 = _Cell(value_2962)
                            _stmt_stack[-1].append(value_2963)
                            value_2964 = local_t2p_l69181_76ed8fb3b5_2956
                            value_2965 = _storage._copy_722c8d56560652(value_2964, False)
                            _stmt_stack[-1].append(value_2965)
                            value_2966 = _Cell(value_2965)
                            _stmt_stack[-1].append(value_2966)
                            value_2967 = _Cell(True)
                            _stmt_stack[-1].append(value_2967)
                            value_2968 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_2960, value_2963, value_2966, value_2967)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2969 = local_t2p_l69181_76ed8fb3b5_2956
                        value_2970 = _storage._copy_722c8d56560652(value_2969, False)
                        _stmt_stack[-1].append(value_2970)
                        value_2971 = value_2970
                    value_2972 = _roots.keep(value_2971)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_2973 = local_t2p_l68955_a9aee73922_5
                        value_2974 = _Cell(value_2973)
                        _stmt_stack[-1].append(value_2974)
                        value_2975 = _Cell("exports")
                        _stmt_stack[-1].append(value_2975)
                        value_2976 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2974, value_2975)
                        _stmt_stack[-1].append(value_2976)
                        local_t2p_l69182_7ca7e2cfbc_2976 = value_2976
                        _roots.scopes[-1].append(local_t2p_l69182_7ca7e2cfbc_2976)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_2978 = "useInsertionEffect"
                        value_2979 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2978,))
                        local_t2p_l69183_5496625bf6_2979 = value_2979
                        _roots.scopes[-1].append(local_t2p_l69183_5496625bf6_2979)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2981 = _Cell("")
                            _stmt_stack[-1].append(value_2981)
                            value_2982 = _Cell(2.0)
                            _stmt_stack[-1].append(value_2982)
                            value_2983 = _Cell("")
                            _stmt_stack[-1].append(value_2983)
                            value_2984 = _Cell(True)
                            _stmt_stack[-1].append(value_2984)
                            value_2985 = _Cell(True)
                            _stmt_stack[-1].append(value_2985)
                            value_2986 = local_t2p_l68993_7091bc5e89_334
                            value_2987 = _Cell(value_2986)
                            _stmt_stack[-1].append(value_2987)
                            def value_2988(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_fcb90359f6bd.fn____npm_cache_packages_40d85676dee7ae0556_979fa3a95a(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_2989 = capture0.get()
                                    value_2990 = _Cell(value_2989)
                                    return value_2988(value_2990)
                                return _Function(unit_fcb90359f6bd.fn____npm_cache_packages_40d85676dee7ae0556_979fa3a95a, invoke, clone, state._function_code(unit_fcb90359f6bd.fn____npm_cache_packages_40d85676dee7ae0556_979fa3a95a), (state, capture0,))
                            value_2991 = _roots.keep(value_2988(value_2987))
                            value_2992 = _Cell(value_2991)
                            _stmt_stack[-1].append(value_2992)
                            value_2993 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_2981, value_2982, value_2983, value_2984, value_2985, value_2992)
                            _stmt_stack[-1].append(value_2993)
                            local_t2p_l69184_99c693ff2e_2993 = value_2993
                            _roots.scopes[-1].append(local_t2p_l69184_99c693ff2e_2993)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_2995 = local_t2p_l69182_7ca7e2cfbc_2976
                            value_2996 = _storage._copy_722c8d56560652(value_2995, False)
                            _stmt_stack[-1].append(value_2996)
                            value_2997 = _Cell(value_2996)
                            _stmt_stack[-1].append(value_2997)
                            value_2998 = local_t2p_l69183_5496625bf6_2979
                            value_2999 = _storage._copy_722c8d56560652(value_2998, False)
                            _stmt_stack[-1].append(value_2999)
                            value_3000 = _Cell(value_2999)
                            _stmt_stack[-1].append(value_3000)
                            value_3001 = local_t2p_l69184_99c693ff2e_2993
                            value_3002 = _storage._copy_722c8d56560652(value_3001, False)
                            _stmt_stack[-1].append(value_3002)
                            value_3003 = _Cell(value_3002)
                            _stmt_stack[-1].append(value_3003)
                            value_3004 = _Cell(True)
                            _stmt_stack[-1].append(value_3004)
                            value_3005 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_2997, value_3000, value_3003, value_3004)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_3006 = local_t2p_l69184_99c693ff2e_2993
                        value_3007 = _storage._copy_722c8d56560652(value_3006, False)
                        _stmt_stack[-1].append(value_3007)
                        value_3008 = value_3007
                    value_3009 = _roots.keep(value_3008)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_3010 = local_t2p_l68955_a9aee73922_5
                        value_3011 = _Cell(value_3010)
                        _stmt_stack[-1].append(value_3011)
                        value_3012 = _Cell("exports")
                        _stmt_stack[-1].append(value_3012)
                        value_3013 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_3011, value_3012)
                        _stmt_stack[-1].append(value_3013)
                        local_t2p_l69185_cec5ff50d8_3013 = value_3013
                        _roots.scopes[-1].append(local_t2p_l69185_cec5ff50d8_3013)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_3015 = "useLayoutEffect"
                        value_3016 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3015,))
                        local_t2p_l69186_6b7e82724d_3016 = value_3016
                        _roots.scopes[-1].append(local_t2p_l69186_6b7e82724d_3016)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_3018 = _Cell("")
                            _stmt_stack[-1].append(value_3018)
                            value_3019 = _Cell(2.0)
                            _stmt_stack[-1].append(value_3019)
                            value_3020 = _Cell("")
                            _stmt_stack[-1].append(value_3020)
                            value_3021 = _Cell(True)
                            _stmt_stack[-1].append(value_3021)
                            value_3022 = _Cell(True)
                            _stmt_stack[-1].append(value_3022)
                            value_3023 = local_t2p_l68993_7091bc5e89_334
                            value_3024 = _Cell(value_3023)
                            _stmt_stack[-1].append(value_3024)
                            def value_3025(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_11d356512a4f.fn____npm_cache_packages_40d85676dee7ae0556_a98c362230(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_3026 = capture0.get()
                                    value_3027 = _Cell(value_3026)
                                    return value_3025(value_3027)
                                return _Function(unit_11d356512a4f.fn____npm_cache_packages_40d85676dee7ae0556_a98c362230, invoke, clone, state._function_code(unit_11d356512a4f.fn____npm_cache_packages_40d85676dee7ae0556_a98c362230), (state, capture0,))
                            value_3028 = _roots.keep(value_3025(value_3024))
                            value_3029 = _Cell(value_3028)
                            _stmt_stack[-1].append(value_3029)
                            value_3030 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_3018, value_3019, value_3020, value_3021, value_3022, value_3029)
                            _stmt_stack[-1].append(value_3030)
                            local_t2p_l69187_1af2ddc119_3030 = value_3030
                            _roots.scopes[-1].append(local_t2p_l69187_1af2ddc119_3030)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_3032 = local_t2p_l69185_cec5ff50d8_3013
                            value_3033 = _storage._copy_722c8d56560652(value_3032, False)
                            _stmt_stack[-1].append(value_3033)
                            value_3034 = _Cell(value_3033)
                            _stmt_stack[-1].append(value_3034)
                            value_3035 = local_t2p_l69186_6b7e82724d_3016
                            value_3036 = _storage._copy_722c8d56560652(value_3035, False)
                            _stmt_stack[-1].append(value_3036)
                            value_3037 = _Cell(value_3036)
                            _stmt_stack[-1].append(value_3037)
                            value_3038 = local_t2p_l69187_1af2ddc119_3030
                            value_3039 = _storage._copy_722c8d56560652(value_3038, False)
                            _stmt_stack[-1].append(value_3039)
                            value_3040 = _Cell(value_3039)
                            _stmt_stack[-1].append(value_3040)
                            value_3041 = _Cell(True)
                            _stmt_stack[-1].append(value_3041)
                            value_3042 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_3034, value_3037, value_3040, value_3041)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_3043 = local_t2p_l69187_1af2ddc119_3030
                        value_3044 = _storage._copy_722c8d56560652(value_3043, False)
                        _stmt_stack[-1].append(value_3044)
                        value_3045 = value_3044
                    value_3046 = _roots.keep(value_3045)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_3047 = local_t2p_l68955_a9aee73922_5
                        value_3048 = _Cell(value_3047)
                        _stmt_stack[-1].append(value_3048)
                        value_3049 = _Cell("exports")
                        _stmt_stack[-1].append(value_3049)
                        value_3050 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_3048, value_3049)
                        _stmt_stack[-1].append(value_3050)
                        local_t2p_l69188_007c491df5_3050 = value_3050
                        _roots.scopes[-1].append(local_t2p_l69188_007c491df5_3050)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_3052 = "useMemo"
                        value_3053 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3052,))
                        local_t2p_l69189_c97f2bc4b8_3053 = value_3053
                        _roots.scopes[-1].append(local_t2p_l69189_c97f2bc4b8_3053)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_3055 = _Cell("")
                            _stmt_stack[-1].append(value_3055)
                            value_3056 = _Cell(2.0)
                            _stmt_stack[-1].append(value_3056)
                            value_3057 = _Cell("")
                            _stmt_stack[-1].append(value_3057)
                            value_3058 = _Cell(True)
                            _stmt_stack[-1].append(value_3058)
                            value_3059 = _Cell(True)
                            _stmt_stack[-1].append(value_3059)
                            value_3060 = local_t2p_l68993_7091bc5e89_334
                            value_3061 = _Cell(value_3060)
                            _stmt_stack[-1].append(value_3061)
                            def value_3062(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_1f9095525dce.fn____npm_cache_packages_40d85676dee7ae0556_526a50373a(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_3063 = capture0.get()
                                    value_3064 = _Cell(value_3063)
                                    return value_3062(value_3064)
                                return _Function(unit_1f9095525dce.fn____npm_cache_packages_40d85676dee7ae0556_526a50373a, invoke, clone, state._function_code(unit_1f9095525dce.fn____npm_cache_packages_40d85676dee7ae0556_526a50373a), (state, capture0,))
                            value_3065 = _roots.keep(value_3062(value_3061))
                            value_3066 = _Cell(value_3065)
                            _stmt_stack[-1].append(value_3066)
                            value_3067 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_3055, value_3056, value_3057, value_3058, value_3059, value_3066)
                            _stmt_stack[-1].append(value_3067)
                            local_t2p_l69190_4e346bfd93_3067 = value_3067
                            _roots.scopes[-1].append(local_t2p_l69190_4e346bfd93_3067)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_3069 = local_t2p_l69188_007c491df5_3050
                            value_3070 = _storage._copy_722c8d56560652(value_3069, False)
                            _stmt_stack[-1].append(value_3070)
                            value_3071 = _Cell(value_3070)
                            _stmt_stack[-1].append(value_3071)
                            value_3072 = local_t2p_l69189_c97f2bc4b8_3053
                            value_3073 = _storage._copy_722c8d56560652(value_3072, False)
                            _stmt_stack[-1].append(value_3073)
                            value_3074 = _Cell(value_3073)
                            _stmt_stack[-1].append(value_3074)
                            value_3075 = local_t2p_l69190_4e346bfd93_3067
                            value_3076 = _storage._copy_722c8d56560652(value_3075, False)
                            _stmt_stack[-1].append(value_3076)
                            value_3077 = _Cell(value_3076)
                            _stmt_stack[-1].append(value_3077)
                            value_3078 = _Cell(True)
                            _stmt_stack[-1].append(value_3078)
                            value_3079 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_3071, value_3074, value_3077, value_3078)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_3080 = local_t2p_l69190_4e346bfd93_3067
                        value_3081 = _storage._copy_722c8d56560652(value_3080, False)
                        _stmt_stack[-1].append(value_3081)
                        value_3082 = value_3081
                    value_3083 = _roots.keep(value_3082)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_3084 = local_t2p_l68955_a9aee73922_5
                        value_3085 = _Cell(value_3084)
                        _stmt_stack[-1].append(value_3085)
                        value_3086 = _Cell("exports")
                        _stmt_stack[-1].append(value_3086)
                        value_3087 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_3085, value_3086)
                        _stmt_stack[-1].append(value_3087)
                        local_t2p_l69191_6592fe95ce_3087 = value_3087
                        _roots.scopes[-1].append(local_t2p_l69191_6592fe95ce_3087)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_3089 = "useOptimistic"
                        value_3090 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3089,))
                        local_t2p_l69192_ad8e4f36b1_3090 = value_3090
                        _roots.scopes[-1].append(local_t2p_l69192_ad8e4f36b1_3090)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_3092 = _Cell("")
                            _stmt_stack[-1].append(value_3092)
                            value_3093 = _Cell(2.0)
                            _stmt_stack[-1].append(value_3093)
                            value_3094 = _Cell("")
                            _stmt_stack[-1].append(value_3094)
                            value_3095 = _Cell(True)
                            _stmt_stack[-1].append(value_3095)
                            value_3096 = _Cell(True)
                            _stmt_stack[-1].append(value_3096)
                            value_3097 = local_t2p_l68993_7091bc5e89_334
                            value_3098 = _Cell(value_3097)
                            _stmt_stack[-1].append(value_3098)
                            def value_3099(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_1034c6c2af5e.fn____npm_cache_packages_40d85676dee7ae0556_3c9aa3adaa(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_3100 = capture0.get()
                                    value_3101 = _Cell(value_3100)
                                    return value_3099(value_3101)
                                return _Function(unit_1034c6c2af5e.fn____npm_cache_packages_40d85676dee7ae0556_3c9aa3adaa, invoke, clone, state._function_code(unit_1034c6c2af5e.fn____npm_cache_packages_40d85676dee7ae0556_3c9aa3adaa), (state, capture0,))
                            value_3102 = _roots.keep(value_3099(value_3098))
                            value_3103 = _Cell(value_3102)
                            _stmt_stack[-1].append(value_3103)
                            value_3104 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_3092, value_3093, value_3094, value_3095, value_3096, value_3103)
                            _stmt_stack[-1].append(value_3104)
                            local_t2p_l69193_02fd3d6a85_3104 = value_3104
                            _roots.scopes[-1].append(local_t2p_l69193_02fd3d6a85_3104)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_3106 = local_t2p_l69191_6592fe95ce_3087
                            value_3107 = _storage._copy_722c8d56560652(value_3106, False)
                            _stmt_stack[-1].append(value_3107)
                            value_3108 = _Cell(value_3107)
                            _stmt_stack[-1].append(value_3108)
                            value_3109 = local_t2p_l69192_ad8e4f36b1_3090
                            value_3110 = _storage._copy_722c8d56560652(value_3109, False)
                            _stmt_stack[-1].append(value_3110)
                            value_3111 = _Cell(value_3110)
                            _stmt_stack[-1].append(value_3111)
                            value_3112 = local_t2p_l69193_02fd3d6a85_3104
                            value_3113 = _storage._copy_722c8d56560652(value_3112, False)
                            _stmt_stack[-1].append(value_3113)
                            value_3114 = _Cell(value_3113)
                            _stmt_stack[-1].append(value_3114)
                            value_3115 = _Cell(True)
                            _stmt_stack[-1].append(value_3115)
                            value_3116 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_3108, value_3111, value_3114, value_3115)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_3117 = local_t2p_l69193_02fd3d6a85_3104
                        value_3118 = _storage._copy_722c8d56560652(value_3117, False)
                        _stmt_stack[-1].append(value_3118)
                        value_3119 = value_3118
                    value_3120 = _roots.keep(value_3119)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_3121 = local_t2p_l68955_a9aee73922_5
                        value_3122 = _Cell(value_3121)
                        _stmt_stack[-1].append(value_3122)
                        value_3123 = _Cell("exports")
                        _stmt_stack[-1].append(value_3123)
                        value_3124 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_3122, value_3123)
                        _stmt_stack[-1].append(value_3124)
                        local_t2p_l69194_7537488335_3124 = value_3124
                        _roots.scopes[-1].append(local_t2p_l69194_7537488335_3124)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_3126 = "useReducer"
                        value_3127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3126,))
                        local_t2p_l69195_d7a99f9fb6_3127 = value_3127
                        _roots.scopes[-1].append(local_t2p_l69195_d7a99f9fb6_3127)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_3129 = _Cell("")
                            _stmt_stack[-1].append(value_3129)
                            value_3130 = _Cell(3.0)
                            _stmt_stack[-1].append(value_3130)
                            value_3131 = _Cell("")
                            _stmt_stack[-1].append(value_3131)
                            value_3132 = _Cell(True)
                            _stmt_stack[-1].append(value_3132)
                            value_3133 = _Cell(True)
                            _stmt_stack[-1].append(value_3133)
                            value_3134 = local_t2p_l68993_7091bc5e89_334
                            value_3135 = _Cell(value_3134)
                            _stmt_stack[-1].append(value_3135)
                            def value_3136(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_090780a643c1.fn____npm_cache_packages_40d85676dee7ae0556_55dfa55b1b(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_3137 = capture0.get()
                                    value_3138 = _Cell(value_3137)
                                    return value_3136(value_3138)
                                return _Function(unit_090780a643c1.fn____npm_cache_packages_40d85676dee7ae0556_55dfa55b1b, invoke, clone, state._function_code(unit_090780a643c1.fn____npm_cache_packages_40d85676dee7ae0556_55dfa55b1b), (state, capture0,))
                            value_3139 = _roots.keep(value_3136(value_3135))
                            value_3140 = _Cell(value_3139)
                            _stmt_stack[-1].append(value_3140)
                            value_3141 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_3129, value_3130, value_3131, value_3132, value_3133, value_3140)
                            _stmt_stack[-1].append(value_3141)
                            local_t2p_l69196_cf70d659de_3141 = value_3141
                            _roots.scopes[-1].append(local_t2p_l69196_cf70d659de_3141)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_3143 = local_t2p_l69194_7537488335_3124
                            value_3144 = _storage._copy_722c8d56560652(value_3143, False)
                            _stmt_stack[-1].append(value_3144)
                            value_3145 = _Cell(value_3144)
                            _stmt_stack[-1].append(value_3145)
                            value_3146 = local_t2p_l69195_d7a99f9fb6_3127
                            value_3147 = _storage._copy_722c8d56560652(value_3146, False)
                            _stmt_stack[-1].append(value_3147)
                            value_3148 = _Cell(value_3147)
                            _stmt_stack[-1].append(value_3148)
                            value_3149 = local_t2p_l69196_cf70d659de_3141
                            value_3150 = _storage._copy_722c8d56560652(value_3149, False)
                            _stmt_stack[-1].append(value_3150)
                            value_3151 = _Cell(value_3150)
                            _stmt_stack[-1].append(value_3151)
                            value_3152 = _Cell(True)
                            _stmt_stack[-1].append(value_3152)
                            value_3153 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_3145, value_3148, value_3151, value_3152)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_3154 = local_t2p_l69196_cf70d659de_3141
                        value_3155 = _storage._copy_722c8d56560652(value_3154, False)
                        _stmt_stack[-1].append(value_3155)
                        value_3156 = value_3155
                    value_3157 = _roots.keep(value_3156)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_3158 = local_t2p_l68955_a9aee73922_5
                        value_3159 = _Cell(value_3158)
                        _stmt_stack[-1].append(value_3159)
                        value_3160 = _Cell("exports")
                        _stmt_stack[-1].append(value_3160)
                        value_3161 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_3159, value_3160)
                        _stmt_stack[-1].append(value_3161)
                        local_t2p_l69197_eaf7a2840c_3161 = value_3161
                        _roots.scopes[-1].append(local_t2p_l69197_eaf7a2840c_3161)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_3163 = "useRef"
                        value_3164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3163,))
                        local_t2p_l69198_d0771dd48e_3164 = value_3164
                        _roots.scopes[-1].append(local_t2p_l69198_d0771dd48e_3164)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_3166 = _Cell("")
                            _stmt_stack[-1].append(value_3166)
                            value_3167 = _Cell(1.0)
                            _stmt_stack[-1].append(value_3167)
                            value_3168 = _Cell("")
                            _stmt_stack[-1].append(value_3168)
                            value_3169 = _Cell(True)
                            _stmt_stack[-1].append(value_3169)
                            value_3170 = _Cell(True)
                            _stmt_stack[-1].append(value_3170)
                            value_3171 = local_t2p_l68993_7091bc5e89_334
                            value_3172 = _Cell(value_3171)
                            _stmt_stack[-1].append(value_3172)
                            def value_3173(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_3a0f796b655e.fn____npm_cache_packages_40d85676dee7ae0556_729db9de17(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_3174 = capture0.get()
                                    value_3175 = _Cell(value_3174)
                                    return value_3173(value_3175)
                                return _Function(unit_3a0f796b655e.fn____npm_cache_packages_40d85676dee7ae0556_729db9de17, invoke, clone, state._function_code(unit_3a0f796b655e.fn____npm_cache_packages_40d85676dee7ae0556_729db9de17), (state, capture0,))
                            value_3176 = _roots.keep(value_3173(value_3172))
                            value_3177 = _Cell(value_3176)
                            _stmt_stack[-1].append(value_3177)
                            value_3178 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_3166, value_3167, value_3168, value_3169, value_3170, value_3177)
                            _stmt_stack[-1].append(value_3178)
                            local_t2p_l69199_3fa6c05100_3178 = value_3178
                            _roots.scopes[-1].append(local_t2p_l69199_3fa6c05100_3178)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_3180 = local_t2p_l69197_eaf7a2840c_3161
                            value_3181 = _storage._copy_722c8d56560652(value_3180, False)
                            _stmt_stack[-1].append(value_3181)
                            value_3182 = _Cell(value_3181)
                            _stmt_stack[-1].append(value_3182)
                            value_3183 = local_t2p_l69198_d0771dd48e_3164
                            value_3184 = _storage._copy_722c8d56560652(value_3183, False)
                            _stmt_stack[-1].append(value_3184)
                            value_3185 = _Cell(value_3184)
                            _stmt_stack[-1].append(value_3185)
                            value_3186 = local_t2p_l69199_3fa6c05100_3178
                            value_3187 = _storage._copy_722c8d56560652(value_3186, False)
                            _stmt_stack[-1].append(value_3187)
                            value_3188 = _Cell(value_3187)
                            _stmt_stack[-1].append(value_3188)
                            value_3189 = _Cell(True)
                            _stmt_stack[-1].append(value_3189)
                            value_3190 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_3182, value_3185, value_3188, value_3189)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_3191 = local_t2p_l69199_3fa6c05100_3178
                        value_3192 = _storage._copy_722c8d56560652(value_3191, False)
                        _stmt_stack[-1].append(value_3192)
                        value_3193 = value_3192
                    value_3194 = _roots.keep(value_3193)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_3195 = local_t2p_l68955_a9aee73922_5
                        value_3196 = _Cell(value_3195)
                        _stmt_stack[-1].append(value_3196)
                        value_3197 = _Cell("exports")
                        _stmt_stack[-1].append(value_3197)
                        value_3198 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_3196, value_3197)
                        _stmt_stack[-1].append(value_3198)
                        local_t2p_l69200_904c6e3862_3198 = value_3198
                        _roots.scopes[-1].append(local_t2p_l69200_904c6e3862_3198)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_3200 = "useState"
                        value_3201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3200,))
                        local_t2p_l69201_266afb3870_3201 = value_3201
                        _roots.scopes[-1].append(local_t2p_l69201_266afb3870_3201)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_3203 = _Cell("")
                            _stmt_stack[-1].append(value_3203)
                            value_3204 = _Cell(1.0)
                            _stmt_stack[-1].append(value_3204)
                            value_3205 = _Cell("")
                            _stmt_stack[-1].append(value_3205)
                            value_3206 = _Cell(True)
                            _stmt_stack[-1].append(value_3206)
                            value_3207 = _Cell(True)
                            _stmt_stack[-1].append(value_3207)
                            value_3208 = local_t2p_l68993_7091bc5e89_334
                            value_3209 = _Cell(value_3208)
                            _stmt_stack[-1].append(value_3209)
                            def value_3210(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_b09022755016.fn____npm_cache_packages_40d85676dee7ae0556_c0d4ebc88d(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_3211 = capture0.get()
                                    value_3212 = _Cell(value_3211)
                                    return value_3210(value_3212)
                                return _Function(unit_b09022755016.fn____npm_cache_packages_40d85676dee7ae0556_c0d4ebc88d, invoke, clone, state._function_code(unit_b09022755016.fn____npm_cache_packages_40d85676dee7ae0556_c0d4ebc88d), (state, capture0,))
                            value_3213 = _roots.keep(value_3210(value_3209))
                            value_3214 = _Cell(value_3213)
                            _stmt_stack[-1].append(value_3214)
                            value_3215 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_3203, value_3204, value_3205, value_3206, value_3207, value_3214)
                            _stmt_stack[-1].append(value_3215)
                            local_t2p_l69202_c22b755878_3215 = value_3215
                            _roots.scopes[-1].append(local_t2p_l69202_c22b755878_3215)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_3217 = local_t2p_l69200_904c6e3862_3198
                            value_3218 = _storage._copy_722c8d56560652(value_3217, False)
                            _stmt_stack[-1].append(value_3218)
                            value_3219 = _Cell(value_3218)
                            _stmt_stack[-1].append(value_3219)
                            value_3220 = local_t2p_l69201_266afb3870_3201
                            value_3221 = _storage._copy_722c8d56560652(value_3220, False)
                            _stmt_stack[-1].append(value_3221)
                            value_3222 = _Cell(value_3221)
                            _stmt_stack[-1].append(value_3222)
                            value_3223 = local_t2p_l69202_c22b755878_3215
                            value_3224 = _storage._copy_722c8d56560652(value_3223, False)
                            _stmt_stack[-1].append(value_3224)
                            value_3225 = _Cell(value_3224)
                            _stmt_stack[-1].append(value_3225)
                            value_3226 = _Cell(True)
                            _stmt_stack[-1].append(value_3226)
                            value_3227 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_3219, value_3222, value_3225, value_3226)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_3228 = local_t2p_l69202_c22b755878_3215
                        value_3229 = _storage._copy_722c8d56560652(value_3228, False)
                        _stmt_stack[-1].append(value_3229)
                        value_3230 = value_3229
                    value_3231 = _roots.keep(value_3230)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_3232 = local_t2p_l68955_a9aee73922_5
                        value_3233 = _Cell(value_3232)
                        _stmt_stack[-1].append(value_3233)
                        value_3234 = _Cell("exports")
                        _stmt_stack[-1].append(value_3234)
                        value_3235 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_3233, value_3234)
                        _stmt_stack[-1].append(value_3235)
                        local_t2p_l69203_ae8c95d0a1_3235 = value_3235
                        _roots.scopes[-1].append(local_t2p_l69203_ae8c95d0a1_3235)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_3237 = "useSyncExternalStore"
                        value_3238 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3237,))
                        local_t2p_l69204_88c051e215_3238 = value_3238
                        _roots.scopes[-1].append(local_t2p_l69204_88c051e215_3238)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_3240 = _Cell("")
                            _stmt_stack[-1].append(value_3240)
                            value_3241 = _Cell(3.0)
                            _stmt_stack[-1].append(value_3241)
                            value_3242 = _Cell("")
                            _stmt_stack[-1].append(value_3242)
                            value_3243 = _Cell(True)
                            _stmt_stack[-1].append(value_3243)
                            value_3244 = _Cell(True)
                            _stmt_stack[-1].append(value_3244)
                            value_3245 = local_t2p_l68993_7091bc5e89_334
                            value_3246 = _Cell(value_3245)
                            _stmt_stack[-1].append(value_3246)
                            def value_3247(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_1f9095525dce.fn____npm_cache_packages_40d85676dee7ae0556_d67b8fb8e2(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_3248 = capture0.get()
                                    value_3249 = _Cell(value_3248)
                                    return value_3247(value_3249)
                                return _Function(unit_1f9095525dce.fn____npm_cache_packages_40d85676dee7ae0556_d67b8fb8e2, invoke, clone, state._function_code(unit_1f9095525dce.fn____npm_cache_packages_40d85676dee7ae0556_d67b8fb8e2), (state, capture0,))
                            value_3250 = _roots.keep(value_3247(value_3246))
                            value_3251 = _Cell(value_3250)
                            _stmt_stack[-1].append(value_3251)
                            value_3252 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_3240, value_3241, value_3242, value_3243, value_3244, value_3251)
                            _stmt_stack[-1].append(value_3252)
                            local_t2p_l69205_d1e3ba0eb0_3252 = value_3252
                            _roots.scopes[-1].append(local_t2p_l69205_d1e3ba0eb0_3252)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_3254 = local_t2p_l69203_ae8c95d0a1_3235
                            value_3255 = _storage._copy_722c8d56560652(value_3254, False)
                            _stmt_stack[-1].append(value_3255)
                            value_3256 = _Cell(value_3255)
                            _stmt_stack[-1].append(value_3256)
                            value_3257 = local_t2p_l69204_88c051e215_3238
                            value_3258 = _storage._copy_722c8d56560652(value_3257, False)
                            _stmt_stack[-1].append(value_3258)
                            value_3259 = _Cell(value_3258)
                            _stmt_stack[-1].append(value_3259)
                            value_3260 = local_t2p_l69205_d1e3ba0eb0_3252
                            value_3261 = _storage._copy_722c8d56560652(value_3260, False)
                            _stmt_stack[-1].append(value_3261)
                            value_3262 = _Cell(value_3261)
                            _stmt_stack[-1].append(value_3262)
                            value_3263 = _Cell(True)
                            _stmt_stack[-1].append(value_3263)
                            value_3264 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_3256, value_3259, value_3262, value_3263)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_3265 = local_t2p_l69205_d1e3ba0eb0_3252
                        value_3266 = _storage._copy_722c8d56560652(value_3265, False)
                        _stmt_stack[-1].append(value_3266)
                        value_3267 = value_3266
                    value_3268 = _roots.keep(value_3267)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_3269 = local_t2p_l68955_a9aee73922_5
                        value_3270 = _Cell(value_3269)
                        _stmt_stack[-1].append(value_3270)
                        value_3271 = _Cell("exports")
                        _stmt_stack[-1].append(value_3271)
                        value_3272 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_3270, value_3271)
                        _stmt_stack[-1].append(value_3272)
                        local_t2p_l69206_26c2f3dec7_3272 = value_3272
                        _roots.scopes[-1].append(local_t2p_l69206_26c2f3dec7_3272)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_3274 = "useTransition"
                        value_3275 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3274,))
                        local_t2p_l69207_579b878c9d_3275 = value_3275
                        _roots.scopes[-1].append(local_t2p_l69207_579b878c9d_3275)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_3277 = _Cell("")
                            _stmt_stack[-1].append(value_3277)
                            value_3278 = _Cell(0.0)
                            _stmt_stack[-1].append(value_3278)
                            value_3279 = _Cell("")
                            _stmt_stack[-1].append(value_3279)
                            value_3280 = _Cell(True)
                            _stmt_stack[-1].append(value_3280)
                            value_3281 = _Cell(True)
                            _stmt_stack[-1].append(value_3281)
                            value_3282 = local_t2p_l68993_7091bc5e89_334
                            value_3283 = _Cell(value_3282)
                            _stmt_stack[-1].append(value_3283)
                            def value_3284(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_e2652c611e83.fn____npm_cache_packages_40d85676dee7ae0556_1901f4af57(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_3285 = capture0.get()
                                    value_3286 = _Cell(value_3285)
                                    return value_3284(value_3286)
                                return _Function(unit_e2652c611e83.fn____npm_cache_packages_40d85676dee7ae0556_1901f4af57, invoke, clone, state._function_code(unit_e2652c611e83.fn____npm_cache_packages_40d85676dee7ae0556_1901f4af57), (state, capture0,))
                            value_3287 = _roots.keep(value_3284(value_3283))
                            value_3288 = _Cell(value_3287)
                            _stmt_stack[-1].append(value_3288)
                            value_3289 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_3277, value_3278, value_3279, value_3280, value_3281, value_3288)
                            _stmt_stack[-1].append(value_3289)
                            local_t2p_l69208_e526a635a2_3289 = value_3289
                            _roots.scopes[-1].append(local_t2p_l69208_e526a635a2_3289)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_3291 = local_t2p_l69206_26c2f3dec7_3272
                            value_3292 = _storage._copy_722c8d56560652(value_3291, False)
                            _stmt_stack[-1].append(value_3292)
                            value_3293 = _Cell(value_3292)
                            _stmt_stack[-1].append(value_3293)
                            value_3294 = local_t2p_l69207_579b878c9d_3275
                            value_3295 = _storage._copy_722c8d56560652(value_3294, False)
                            _stmt_stack[-1].append(value_3295)
                            value_3296 = _Cell(value_3295)
                            _stmt_stack[-1].append(value_3296)
                            value_3297 = local_t2p_l69208_e526a635a2_3289
                            value_3298 = _storage._copy_722c8d56560652(value_3297, False)
                            _stmt_stack[-1].append(value_3298)
                            value_3299 = _Cell(value_3298)
                            _stmt_stack[-1].append(value_3299)
                            value_3300 = _Cell(True)
                            _stmt_stack[-1].append(value_3300)
                            value_3301 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_3293, value_3296, value_3299, value_3300)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_3302 = local_t2p_l69208_e526a635a2_3289
                        value_3303 = _storage._copy_722c8d56560652(value_3302, False)
                        _stmt_stack[-1].append(value_3303)
                        value_3304 = value_3303
                    value_3305 = _roots.keep(value_3304)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_3306 = local_t2p_l68955_a9aee73922_5
                        value_3307 = _Cell(value_3306)
                        _stmt_stack[-1].append(value_3307)
                        value_3308 = _Cell("exports")
                        _stmt_stack[-1].append(value_3308)
                        value_3309 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_3307, value_3308)
                        _stmt_stack[-1].append(value_3309)
                        local_t2p_l69209_7059339db1_3309 = value_3309
                        _roots.scopes[-1].append(local_t2p_l69209_7059339db1_3309)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_3311 = "version"
                        value_3312 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3311,))
                        local_t2p_l69210_43e3747162_3312 = value_3312
                        _roots.scopes[-1].append(local_t2p_l69210_43e3747162_3312)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_3314 = "19.3.1"
                            value_3315 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_3314,))
                            local_t2p_l69211_3fa616d795_3315 = value_3315
                            _roots.scopes[-1].append(local_t2p_l69211_3fa616d795_3315)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_3317 = local_t2p_l69209_7059339db1_3309
                            value_3318 = _storage._copy_722c8d56560652(value_3317, False)
                            _stmt_stack[-1].append(value_3318)
                            value_3319 = _Cell(value_3318)
                            _stmt_stack[-1].append(value_3319)
                            value_3320 = local_t2p_l69210_43e3747162_3312
                            value_3321 = _storage._copy_722c8d56560652(value_3320, False)
                            _stmt_stack[-1].append(value_3321)
                            value_3322 = _Cell(value_3321)
                            _stmt_stack[-1].append(value_3322)
                            value_3323 = local_t2p_l69211_3fa616d795_3315
                            value_3324 = _storage._copy_722c8d56560652(value_3323, False)
                            _stmt_stack[-1].append(value_3324)
                            value_3325 = _Cell(value_3324)
                            _stmt_stack[-1].append(value_3325)
                            value_3326 = _Cell(True)
                            _stmt_stack[-1].append(value_3326)
                            value_3327 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_3319, value_3322, value_3325, value_3326)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_3328 = local_t2p_l69211_3fa616d795_3315
                        value_3329 = _storage._copy_722c8d56560652(value_3328, False)
                        _stmt_stack[-1].append(value_3329)
                        value_3330 = value_3329
                    value_3331 = _roots.keep(value_3330)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_b50e5c6805 = False
def fn____npm_cache_packages_40d85676dee7ae0556_b50e5c6805(state, local_t2p_l69212_65edfed716_0):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_b50e5c6805"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_b50e5c6805, unit_6aa0769f0a9b
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_b50e5c6805:
        from pcc_node_runtime.runtime.units.runtime_source.commonjs_843e2d6de5.functions import part_4 as unit_6aa0769f0a9b
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_b50e5c6805 = True
    with state._heap.frame(state, (local_t2p_l69212_65edfed716_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l69212_65edfed716_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_6aa0769f0a9b.fn_t2p_rt_commonjs_ts_jsCommonJsUnresolved__b673cfbc27(state, value_3)
                _stmt_stack[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_60123c1756 = False
def fn____npm_cache_packages_40d85676dee7ae0556_60123c1756(state, local_t2p_l69341_7bc2894f43_0, local_t2p_l69342_482000e9b4_1, local_t2p_l69343_21daa8da43_2, local_t2p_l69344_030abe5347_3, local_t2p_l69345_7b8f64fade_4, local_t2p_l69346_e53275afe8_5):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_60123c1756"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_60123c1756, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_60123c1756:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_60123c1756 = True
    with state._heap.frame(state, (local_t2p_l69341_7bc2894f43_0, local_t2p_l69342_482000e9b4_1, local_t2p_l69343_21daa8da43_2, local_t2p_l69344_030abe5347_3, local_t2p_l69345_7b8f64fade_4, local_t2p_l69346_e53275afe8_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("object")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l69347_0e1f427908_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l69347_0e1f427908_9.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = local_t2p_l69347_0e1f427908_9.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l69346_e53275afe8_5.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _storage._copy_722c8d56560652(value_18, False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_17, value_20)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_22 = "object"
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l69347_0e1f427908_9.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell("object")
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_26, value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_29)
                        value_31 = value_30
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_24, value_33)
                        value_35 = value_34
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_35,))
                        _stmt_stack[-1].append(value_36)
                        local_t2p_l69348_9ba200b3dd_36 = _roots.bind(_Cell(value_36))
                    except (_Return, _Thrown) as _stmt_error:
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
                        while True:
                            try:
                                value_38 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_38:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_39 = local_t2p_l69348_9ba200b3dd_36.get()
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _storage._copy_722c8d56560652(value_39, False)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_41)
                                    if value_42:
                                        def value_43():
                                            with _roots.heap.statement_context:
                                                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                _stmt_stack[-1].append(value_44)
                                                value_45 = _Cell(value_44)
                                                _stmt_stack[-1].append(value_45)
                                                value_46 = local_t2p_l69347_0e1f427908_9.get()
                                                _stmt_stack[-1].append(value_46)
                                                value_47 = _Cell(value_46)
                                                _stmt_stack[-1].append(value_47)
                                                value_48 = _Cell("object")
                                                _stmt_stack[-1].append(value_48)
                                                value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_47, value_48)
                                                _stmt_stack[-1].append(value_49)
                                                value_50 = _Cell(value_49)
                                                _stmt_stack[-1].append(value_50)
                                                value_51 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_45, value_50)
                                                value_52 = not (value_51)
                                                value_53 = value_52
                                                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_53,))
                                                _stmt_stack[-1].append(value_54)
                                                local_t2p_l69348_9ba200b3dd_36.value = _storage._store_722c8d56560652(local_t2p_l69348_9ba200b3dd_36.value, value_54)
                                        value_43()
                                    else:
                                        def value_55():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_55()
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_56 = local_t2p_l69348_9ba200b3dd_36.get()
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _storage._copy_722c8d56560652(value_56, False)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_58)
                                    if value_59:
                                        def value_60():
                                            with _roots.heap.statement_context:
                                                value_61 = local_t2p_l69347_0e1f427908_9.get()
                                                _stmt_stack[-1].append(value_61)
                                                value_62 = _Cell(value_61)
                                                _stmt_stack[-1].append(value_62)
                                                value_63 = _Cell("object")
                                                _stmt_stack[-1].append(value_63)
                                                value_64 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_62, value_63)
                                                _stmt_stack[-1].append(value_64)
                                                value_65 = _Cell(value_64)
                                                _stmt_stack[-1].append(value_65)
                                                value_66 = _Cell("$$typeof")
                                                _stmt_stack[-1].append(value_66)
                                                value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_65, value_66)
                                                _stmt_stack[-1].append(value_67)
                                                value_68 = _Cell(value_67)
                                                _stmt_stack[-1].append(value_68)
                                                value_69 = local_t2p_l69341_7bc2894f43_0.get()
                                                _stmt_stack[-1].append(value_69)
                                                value_70 = _Cell(value_69)
                                                _stmt_stack[-1].append(value_70)
                                                value_71 = _Cell("REACT_ELEMENT_TYPE")
                                                _stmt_stack[-1].append(value_71)
                                                value_72 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_70, value_71)
                                                _stmt_stack[-1].append(value_72)
                                                value_73 = _Cell(value_72)
                                                _stmt_stack[-1].append(value_73)
                                                value_74 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_68, value_73)
                                                value_75 = value_74
                                                value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_75,))
                                                _stmt_stack[-1].append(value_76)
                                                local_t2p_l69348_9ba200b3dd_36.value = _storage._store_722c8d56560652(local_t2p_l69348_9ba200b3dd_36.value, value_76)
                                        value_60()
                                    else:
                                        def value_77():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_77()
                                except (_Return, _Thrown) as _stmt_error:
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
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_78 = local_t2p_l69348_9ba200b3dd_36.get()
                    _stmt_stack[-1].append(value_78)
                    value_79 = _storage._copy_722c8d56560652(value_78, False)
                    _stmt_stack[-1].append(value_79)
                    value_80 = value_79
                _roots.operands[0].append(value_80)
                return value_80
            except (_Return, _Thrown) as _stmt_error:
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
                value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_81)
                return value_81
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_40d85676dee7ae0556_e2c818982d = False
def fn____npm_cache_packages_40d85676dee7ae0556_e2c818982d(state, local_t2p_l69421_e591191ad8_0, local_t2p_l69422_4fe4762c7a_1, local_t2p_l69423_142c96d759_2, local_t2p_l69424_b3b956ceed_3, local_t2p_l69425_339478ac35_4, local_t2p_l69426_0360a389df_5):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_e2c818982d"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_e2c818982d, unit_4d89f1d7a209, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_e2c818982d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_e2c818982d = True
    with state._heap.frame(state, (local_t2p_l69421_e591191ad8_0, local_t2p_l69422_4fe4762c7a_1, local_t2p_l69423_142c96d759_2, local_t2p_l69424_b3b956ceed_3, local_t2p_l69425_339478ac35_4, local_t2p_l69426_0360a389df_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("error")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l69427_3688ff7b67_9 = value_9
                _roots.scopes[-1].append(local_t2p_l69427_3688ff7b67_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l69427_3688ff7b67_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = local_t2p_l69427_3688ff7b67_9
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l69426_0360a389df_5.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _storage._copy_722c8d56560652(value_18, False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_17, value_20)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_22 = "pending"
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l69421_e591191ad8_0.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell("thenable")
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_26, value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell("status")
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_29, value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_24, value_32)
                        value_34 = value_33
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_34,))
                        _stmt_stack[-1].append(value_35)
                        local_t2p_l69428_41a52198e0_35 = value_35
                        _roots.scopes[-1].append(local_t2p_l69428_41a52198e0_35)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_37 = local_t2p_l69428_41a52198e0_35
                    value_38 = _storage._copy_722c8d56560652(value_37, False)
                    _stmt_stack[-1].append(value_38)
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_39)
                    if value_40:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_42 = local_t2p_l69421_e591191ad8_0.get()
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = _Cell(value_42)
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = _Cell("thenable")
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_43, value_44)
                                        _stmt_stack[-1].append(value_45)
                                        local_t2p_l69429_45012a11cf_45 = value_45
                                        _roots.scopes[-1].append(local_t2p_l69429_45012a11cf_45)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_47 = "status"
                                        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
                                        local_t2p_l69430_bc0fe71109_48 = value_48
                                        _roots.scopes[-1].append(local_t2p_l69430_bc0fe71109_48)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        try:
                                            value_50 = "rejected"
                                            value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
                                            local_t2p_l69431_443b483f73_51 = value_51
                                            _roots.scopes[-1].append(local_t2p_l69431_443b483f73_51)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_53 = local_t2p_l69429_45012a11cf_45
                                            value_54 = _storage._copy_722c8d56560652(value_53, False)
                                            _stmt_stack[-1].append(value_54)
                                            value_55 = _Cell(value_54)
                                            _stmt_stack[-1].append(value_55)
                                            value_56 = local_t2p_l69430_bc0fe71109_48
                                            value_57 = _storage._copy_722c8d56560652(value_56, False)
                                            _stmt_stack[-1].append(value_57)
                                            value_58 = _Cell(value_57)
                                            _stmt_stack[-1].append(value_58)
                                            value_59 = local_t2p_l69431_443b483f73_51
                                            value_60 = _storage._copy_722c8d56560652(value_59, False)
                                            _stmt_stack[-1].append(value_60)
                                            value_61 = _Cell(value_60)
                                            _stmt_stack[-1].append(value_61)
                                            value_62 = _Cell(True)
                                            _stmt_stack[-1].append(value_62)
                                            value_63 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_55, value_58, value_61, value_62)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_64 = local_t2p_l69431_443b483f73_51
                                        value_65 = _storage._copy_722c8d56560652(value_64, False)
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = value_65
                                    value_67 = _roots.keep(value_66)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_68 = local_t2p_l69421_e591191ad8_0.get()
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _Cell("thenable")
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_69, value_70)
                                    _stmt_stack[-1].append(value_71)
                                    local_t2p_l69432_6b91849b8d_71 = value_71
                                    _roots.scopes[-1].append(local_t2p_l69432_6b91849b8d_71)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_73 = "reason"
                                    value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_73,))
                                    local_t2p_l69433_f2f9d806c3_74 = value_74
                                    _roots.scopes[-1].append(local_t2p_l69433_f2f9d806c3_74)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_76 = local_t2p_l69427_3688ff7b67_9
                                        value_77 = _Cell(value_76)
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = _Cell("error")
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_77, value_78)
                                        _stmt_stack[-1].append(value_79)
                                        local_t2p_l69434_8ad80a1d37_79 = value_79
                                        _roots.scopes[-1].append(local_t2p_l69434_8ad80a1d37_79)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_81 = local_t2p_l69432_6b91849b8d_71
                                        value_82 = _storage._copy_722c8d56560652(value_81, False)
                                        _stmt_stack[-1].append(value_82)
                                        value_83 = _Cell(value_82)
                                        _stmt_stack[-1].append(value_83)
                                        value_84 = local_t2p_l69433_f2f9d806c3_74
                                        value_85 = _storage._copy_722c8d56560652(value_84, False)
                                        _stmt_stack[-1].append(value_85)
                                        value_86 = _Cell(value_85)
                                        _stmt_stack[-1].append(value_86)
                                        value_87 = local_t2p_l69434_8ad80a1d37_79
                                        value_88 = _storage._copy_722c8d56560652(value_87, False)
                                        _stmt_stack[-1].append(value_88)
                                        value_89 = _Cell(value_88)
                                        _stmt_stack[-1].append(value_89)
                                        value_90 = _Cell(True)
                                        _stmt_stack[-1].append(value_90)
                                        value_91 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_83, value_86, value_89, value_90)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_92 = local_t2p_l69434_8ad80a1d37_79
                                    value_93 = _storage._copy_722c8d56560652(value_92, False)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = value_93
                                value_95 = _roots.keep(value_94)
                            value_96 = _roots.keep(value_95)
                        value_41 = value_96
                    else:
                        value_97 = local_t2p_l69428_41a52198e0_35
                        value_98 = _storage._copy_722c8d56560652(value_97, False)
                        _stmt_stack[-1].append(value_98)
                        value_41 = value_98
                    value_99 = _roots.keep(value_41)
            except (_Return, _Thrown) as _stmt_error:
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
                value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_100)
                return value_100
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_40d85676dee7ae0556_7e5659dac5 = False
def fn____npm_cache_packages_40d85676dee7ae0556_7e5659dac5(state, local_t2p_l69475_f566dd9df1_0, local_t2p_l69476_bcf927b789_1, local_t2p_l69477_2a0e7473b2_2, local_t2p_l69478_880b149278_3):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_7e5659dac5"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_7e5659dac5, unit_51fda80c043a, unit_e2652c611e83
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_7e5659dac5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_9 as unit_e2652c611e83
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_7e5659dac5 = True
    with state._heap.frame(state, (local_t2p_l69475_f566dd9df1_0, local_t2p_l69476_bcf927b789_1, local_t2p_l69477_2a0e7473b2_2, local_t2p_l69478_880b149278_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l69478_880b149278_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l69475_f566dd9df1_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l69476_bcf927b789_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l69477_2a0e7473b2_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l69478_880b149278_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_e2652c611e83.fn____npm_cache_packages_40d85676dee7ae0556_c1354ca8ff(state, value_6, value_9, value_12, value_15, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_ea1f6ec1e9 = False
def fn____npm_cache_packages_40d85676dee7ae0556_ea1f6ec1e9(state, local_t2p_l69959_c5960bdd2e_0, local_t2p_l69960_4b23ee75ff_1, local_t2p_l69961_d77a109cca_2, local_t2p_l69962_08371ff061_3, local_t2p_l69963_9b92a863a7_4):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_ea1f6ec1e9"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_ea1f6ec1e9, unit_1f9095525dce, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_ea1f6ec1e9:
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_d as unit_1f9095525dce
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_ea1f6ec1e9 = True
    with state._heap.frame(state, (local_t2p_l69959_c5960bdd2e_0, local_t2p_l69960_4b23ee75ff_1, local_t2p_l69961_d77a109cca_2, local_t2p_l69962_08371ff061_3, local_t2p_l69963_9b92a863a7_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l69959_c5960bdd2e_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l69963_9b92a863a7_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l69960_4b23ee75ff_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l69961_d77a109cca_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l69962_08371ff061_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l69963_9b92a863a7_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_1f9095525dce.fn____npm_cache_packages_40d85676dee7ae0556_86aefe057d(state, value_7, value_9, value_12, value_15, value_18, value_23)
                _stmt_stack[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_5817663586 = False
def fn____npm_cache_packages_40d85676dee7ae0556_5817663586(state, local_t2p_l70035_7699fdfcce_0, local_t2p_l70036_d8a2144fad_1, local_t2p_l70037_08bc9c53f6_2, local_t2p_l70038_82ab59658b_3, local_t2p_l70039_c238f79f3a_4):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_5817663586"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_5817663586, unit_1f9095525dce, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_5817663586:
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_d as unit_1f9095525dce
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_5817663586 = True
    with state._heap.frame(state, (local_t2p_l70035_7699fdfcce_0, local_t2p_l70036_d8a2144fad_1, local_t2p_l70037_08bc9c53f6_2, local_t2p_l70038_82ab59658b_3, local_t2p_l70039_c238f79f3a_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("fn")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l70040_ecf18ca192_8 = value_8
                _roots.scopes[-1].append(local_t2p_l70040_ecf18ca192_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l70040_ecf18ca192_8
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
                value_15 = local_t2p_l70040_ecf18ca192_8
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l70039_c238f79f3a_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_16, value_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = _Cell("")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(True)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(True)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l70040_ecf18ca192_8
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                def value_28(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_1f9095525dce.fn____npm_cache_packages_40d85676dee7ae0556_f13644d938(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_29 = capture0.get()
                        value_30 = _Cell(value_29)
                        return value_28(value_30)
                    return _Function(unit_1f9095525dce.fn____npm_cache_packages_40d85676dee7ae0556_f13644d938, invoke, clone, state._function_code(unit_1f9095525dce.fn____npm_cache_packages_40d85676dee7ae0556_f13644d938), (state, capture0,))
                value_31 = _roots.keep(value_28(value_27))
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_21, value_22, value_23, value_24, value_25, value_32)
                _stmt_stack[-1].append(value_33)
                _roots.operands[0].append(value_33)
                return value_33
            except (_Return, _Thrown) as _stmt_error:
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
                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_34)
                return value_34
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_40d85676dee7ae0556_6b5b1756bb = False
def fn____npm_cache_packages_40d85676dee7ae0556_6b5b1756bb(state, local_t2p_l70126_64d3eefd51_0, local_t2p_l70127_a194c3e2f6_1, local_t2p_l70128_d485ee2210_2, local_t2p_l70129_dcab9de7dd_3, local_t2p_l70130_43837e7afb_4, local_t2p_l70131_39cff65d8e_5):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_6b5b1756bb"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_6b5b1756bb, unit_51fda80c043a, unit_fcb90359f6bd
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_6b5b1756bb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_2 as unit_fcb90359f6bd
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_6b5b1756bb = True
    with state._heap.frame(state, (local_t2p_l70126_64d3eefd51_0, local_t2p_l70127_a194c3e2f6_1, local_t2p_l70128_d485ee2210_2, local_t2p_l70129_dcab9de7dd_3, local_t2p_l70130_43837e7afb_4, local_t2p_l70131_39cff65d8e_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l70126_64d3eefd51_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l70127_a194c3e2f6_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l70131_39cff65d8e_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l70128_d485ee2210_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l70129_dcab9de7dd_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l70130_43837e7afb_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l70131_39cff65d8e_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(0.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_fcb90359f6bd.fn____npm_cache_packages_40d85676dee7ae0556_adc8461fce(state, value_8, value_10, value_12, value_15, value_18, value_21, value_26)
                _stmt_stack[-1].append(value_27)
                _roots.operands[0].append(value_27)
                return value_27
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_85ed37b5d1 = False
def fn____npm_cache_packages_40d85676dee7ae0556_85ed37b5d1(state, local_t2p_l70243_f8e95b6fa5_0, local_t2p_l70244_e35d27b965_1, local_t2p_l70245_bb486aab33_2, local_t2p_l70246_1ece5bee96_3, local_t2p_l70247_27eab044f1_4):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_85ed37b5d1"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_85ed37b5d1, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_85ed37b5d1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_85ed37b5d1 = True
    with state._heap.frame(state, (local_t2p_l70243_f8e95b6fa5_0, local_t2p_l70244_e35d27b965_1, local_t2p_l70245_bb486aab33_2, local_t2p_l70246_1ece5bee96_3, local_t2p_l70247_27eab044f1_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l70243_f8e95b6fa5_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("ReactSharedInternals")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("H")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l70248_3b57699970_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l70248_3b57699970_12)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_14 = local_t2p_l70248_3b57699970_12
                        value_15 = _storage._copy_722c8d56560652(value_14, False)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = "useCacheRefresh"
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_16, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l70249_ca84679c6e_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l70249_ca84679c6e_20)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_22 = local_t2p_l70248_3b57699970_12
                        value_23 = _storage._copy_722c8d56560652(value_22, False)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l70249_ca84679c6e_20
                        value_26 = _storage._copy_722c8d56560652(value_25, False)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_24, value_27)
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l70250_142f939e46_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l70250_142f939e46_28)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = local_t2p_l70250_142f939e46_28
                    value_31 = _storage._copy_722c8d56560652(value_30, False)
                    _stmt_stack[-1].append(value_31)
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = local_t2p_l70248_3b57699970_12
                    value_34 = _storage._copy_722c8d56560652(value_33, False)
                    _stmt_stack[-1].append(value_34)
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = local_t2p_l70249_ca84679c6e_20
                    value_37 = _storage._copy_722c8d56560652(value_36, False)
                    _stmt_stack[-1].append(value_37)
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    with _roots.heap.scope_context:
                        try:
                            value_39 = _Vector([], 0)
                            local_t2p_l70251_eba126f433_39 = _roots.bind(_Cell(value_39))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_41 = _roots.keep(local_t2p_l70251_eba126f433_39)
                        value_42 = value_41
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_32, value_35, value_38, value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = value_44
                _roots.operands[0].append(value_45)
                return value_45
            except (_Return, _Thrown) as _stmt_error:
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
                value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_46)
                return value_46
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_40d85676dee7ae0556_e5c2bf8251 = False
def fn____npm_cache_packages_40d85676dee7ae0556_e5c2bf8251(state, local_t2p_l70268_dd004fcde0_0, local_t2p_l70269_f7703e3d1b_1, local_t2p_l70270_a968af0c31_2, local_t2p_l70271_643f739add_3, local_t2p_l70272_cf6e1d7be9_4):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_e5c2bf8251"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_e5c2bf8251, unit_4f305b13f833, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_e5c2bf8251:
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_a as unit_4f305b13f833
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_e5c2bf8251 = True
    with state._heap.frame(state, (local_t2p_l70268_dd004fcde0_0, local_t2p_l70269_f7703e3d1b_1, local_t2p_l70270_a968af0c31_2, local_t2p_l70271_643f739add_3, local_t2p_l70272_cf6e1d7be9_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l70268_dd004fcde0_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l70272_cf6e1d7be9_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l70269_f7703e3d1b_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l70270_a968af0c31_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l70271_643f739add_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l70272_cf6e1d7be9_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_4f305b13f833.fn____npm_cache_packages_40d85676dee7ae0556_11ec1f72a6(state, value_7, value_9, value_12, value_15, value_18, value_23)
                _stmt_stack[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_2e168a99d8 = False
def fn____npm_cache_packages_40d85676dee7ae0556_2e168a99d8(state, local_t2p_l70439_0b20345aeb_0, local_t2p_l70440_801de26c81_1, local_t2p_l70441_9f6333b0b2_2, local_t2p_l70442_73cd99863e_3, local_t2p_l70443_0b64b5b86f_4, local_t2p_l70444_816b5179f9_5, local_t2p_l70445_0a0f91d9d7_6):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_2e168a99d8"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_2e168a99d8, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_2e168a99d8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_2e168a99d8 = True
    with state._heap.frame(state, (local_t2p_l70439_0b20345aeb_0, local_t2p_l70440_801de26c81_1, local_t2p_l70441_9f6333b0b2_2, local_t2p_l70442_73cd99863e_3, local_t2p_l70443_0b64b5b86f_4, local_t2p_l70444_816b5179f9_5, local_t2p_l70445_0a0f91d9d7_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("create")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l70446_cfab8233b6_10 = value_10
                _roots.scopes[-1].append(local_t2p_l70446_cfab8233b6_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l70446_cfab8233b6_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_15)
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = _Cell("deps")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l70447_36c89e6b5d_19 = value_19
                _roots.scopes[-1].append(local_t2p_l70447_36c89e6b5d_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l70447_36c89e6b5d_19
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_24)
            except (_Return, _Thrown) as _stmt_error:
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
                value_26 = local_t2p_l70446_cfab8233b6_10
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l70444_816b5179f9_5.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _storage._copy_722c8d56560652(value_28, False)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_27, value_30)
            except (_Return, _Thrown) as _stmt_error:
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
                value_32 = local_t2p_l70447_36c89e6b5d_19
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l70445_0a0f91d9d7_6.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _storage._copy_722c8d56560652(value_34, False)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_33, value_36)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_38 = local_t2p_l70439_0b20345aeb_0.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell("ReactSharedInternals")
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_39, value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell("H")
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, value_43)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l70448_4c10e64af9_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l70448_4c10e64af9_44)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_46 = local_t2p_l70448_4c10e64af9_44
                        value_47 = _storage._copy_722c8d56560652(value_46, False)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = "useLayoutEffect"
                        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_48, value_51)
                        _stmt_stack[-1].append(value_52)
                        local_t2p_l70449_56b04129e5_52 = value_52
                        _roots.scopes[-1].append(local_t2p_l70449_56b04129e5_52)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_54 = local_t2p_l70448_4c10e64af9_44
                        value_55 = _storage._copy_722c8d56560652(value_54, False)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l70449_56b04129e5_52
                        value_58 = _storage._copy_722c8d56560652(value_57, False)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_56, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l70450_385410e39f_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l70450_385410e39f_60)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_62 = local_t2p_l70450_385410e39f_60
                    value_63 = _storage._copy_722c8d56560652(value_62, False)
                    _stmt_stack[-1].append(value_63)
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = local_t2p_l70448_4c10e64af9_44
                    value_66 = _storage._copy_722c8d56560652(value_65, False)
                    _stmt_stack[-1].append(value_66)
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = local_t2p_l70449_56b04129e5_52
                    value_69 = _storage._copy_722c8d56560652(value_68, False)
                    _stmt_stack[-1].append(value_69)
                    value_70 = _Cell(value_69)
                    _stmt_stack[-1].append(value_70)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_71 = local_t2p_l70446_cfab8233b6_10
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = _Cell("create")
                            _stmt_stack[-1].append(value_73)
                            value_74 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_72, value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = _Cell(value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = local_t2p_l70447_36c89e6b5d_19
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell("deps")
                            _stmt_stack[-1].append(value_78)
                            value_79 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_77, value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = _roots.keep(_Vector([value_75, value_80], 2))
                            local_t2p_l70451_7655329e8f_81 = _roots.bind(_Cell(value_81))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_83 = _roots.keep(local_t2p_l70451_7655329e8f_81)
                        value_84 = value_83
                    value_85 = _Cell(value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_64, value_67, value_70, value_85)
                    _stmt_stack[-1].append(value_86)
                    value_87 = value_86
                _roots.operands[0].append(value_87)
                return value_87
            except (_Return, _Thrown) as _stmt_error:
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
                value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_88)
                return value_88
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
