# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cosmokit_src_types_ts_t2p_module__abd34a97d9 = False
def fn_vendor_cosmokit_src_types_ts_t2p_module__abd34a97d9(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_module__abd34a97d9"
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_module__abd34a97d9, unit_51791948b70b, unit_609d2319c44d, unit_613f6f1db720, unit_73e301235121, unit_a0e25d4f9ffb, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_cf49a410868e, unit_d79bc5f7d0bd, unit_e7971e324c9e, unit_f182af95c2a4, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_module__abd34a97d9:
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_b as unit_51791948b70b
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_7 as unit_609d2319c44d
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_a as unit_613f6f1db720
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_0 as unit_a0e25d4f9ffb
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_e as unit_cf49a410868e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cosmokit.src import types_ca1fd5993e as unit_e7971e324c9e
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_3 as unit_f182af95c2a4
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_module__abd34a97d9 = True
    try:
        value_1 = state.global_vendor_cosmokit_src_types_ts_Binary_1319_f32c0eee78
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNamespaceObject_f05999bebe(state, value_1, True)
        local_t2p_l134_a802cd0be7_2 = value_2
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "fromSource", True, True)
        local_t2p_l135_096085a258_4 = value_4
        value_6 = local_t2p_l135_096085a258_4
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_6, value_7, True)
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "toBase64", True, True)
        local_t2p_l136_ae846fa7aa_9 = value_9
        value_11 = local_t2p_l136_ae846fa7aa_9
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_12, True)
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "fromBase64", True, True)
        local_t2p_l137_81d478ef98_14 = value_14
        value_16 = local_t2p_l137_81d478ef98_14
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_17, True)
        value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "toHex", True, True)
        local_t2p_l138_ca7e7b6362_19 = value_19
        value_21 = local_t2p_l138_ca7e7b6362_19
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_22, True)
        value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "fromHex", True, True)
        local_t2p_l139_5521bc3a57_24 = value_24
        value_26 = local_t2p_l139_5521bc3a57_24
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_27, True)
        value_29 = local_t2p_l135_096085a258_4
        def value_30():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_cf49a410868e.fn_vendor_cosmokit_src_types_ts_t2p_call_15_48acd1528b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_30()
            return _Function(unit_cf49a410868e.fn_vendor_cosmokit_src_types_ts_t2p_call_15_48acd1528b, invoke, clone, state._function_code(unit_cf49a410868e.fn_vendor_cosmokit_src_types_ts_t2p_call_15_48acd1528b), (state, ))
        value_31 = value_30()
        value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "fromSource", 1.0, "", True, True, value_31, True)
        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_29, value_32, True)
        value_34 = local_t2p_l136_ae846fa7aa_9
        value_35 = local_t2p_l135_096085a258_4
        value_36 = _Cell(value_35)
        def value_37(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_f182af95c2a4.fn_vendor_cosmokit_src_types_ts_t2p_call_18_f688599414(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_38 = capture0._value if not capture0._state else capture0.get()
                value_39 = _Cell(value_38)
                return value_37(value_39)
            return _Function(unit_f182af95c2a4.fn_vendor_cosmokit_src_types_ts_t2p_call_18_f688599414, invoke, clone, state._function_code(unit_f182af95c2a4.fn_vendor_cosmokit_src_types_ts_t2p_call_18_f688599414), (state, capture0,))
        value_40 = value_37(value_36)
        value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "toBase64", 1.0, "", True, True, value_40, True)
        value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_34, value_41, True)
        value_43 = local_t2p_l137_81d478ef98_14
        value_44 = local_t2p_l135_096085a258_4
        value_45 = _Cell(value_44)
        def value_46(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_609d2319c44d.fn_vendor_cosmokit_src_types_ts_t2p_call_22_0573cdc9e2(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_47 = capture0._value if not capture0._state else capture0.get()
                value_48 = _Cell(value_47)
                return value_46(value_48)
            return _Function(unit_609d2319c44d.fn_vendor_cosmokit_src_types_ts_t2p_call_22_0573cdc9e2, invoke, clone, state._function_code(unit_609d2319c44d.fn_vendor_cosmokit_src_types_ts_t2p_call_22_0573cdc9e2), (state, capture0,))
        value_49 = value_46(value_45)
        value_50 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "fromBase64", 1.0, "", True, True, value_49, True)
        value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_43, value_50, True)
        value_52 = local_t2p_l138_ca7e7b6362_19
        value_53 = local_t2p_l135_096085a258_4
        value_54 = _Cell(value_53)
        def value_55(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_51791948b70b.fn_vendor_cosmokit_src_types_ts_t2p_call_24_4a1b079f32(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_56 = capture0._value if not capture0._state else capture0.get()
                value_57 = _Cell(value_56)
                return value_55(value_57)
            return _Function(unit_51791948b70b.fn_vendor_cosmokit_src_types_ts_t2p_call_24_4a1b079f32, invoke, clone, state._function_code(unit_51791948b70b.fn_vendor_cosmokit_src_types_ts_t2p_call_24_4a1b079f32), (state, capture0,))
        value_58 = value_55(value_54)
        value_59 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "toHex", 1.0, "", True, True, value_58, True)
        value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_52, value_59, True)
        value_61 = local_t2p_l139_5521bc3a57_24
        value_62 = local_t2p_l135_096085a258_4
        value_63 = _Cell(value_62)
        def value_64(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_613f6f1db720.fn_vendor_cosmokit_src_types_ts_t2p_call_27_27cf75a4d0(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_65 = capture0._value if not capture0._state else capture0.get()
                value_66 = _Cell(value_65)
                return value_64(value_66)
            return _Function(unit_613f6f1db720.fn_vendor_cosmokit_src_types_ts_t2p_call_27_27cf75a4d0, invoke, clone, state._function_code(unit_613f6f1db720.fn_vendor_cosmokit_src_types_ts_t2p_call_27_27cf75a4d0), (state, capture0,))
        value_67 = value_64(value_63)
        value_68 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "fromHex", 1.0, "", True, True, value_67, True)
        value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_61, value_68, True)
        value_70 = local_t2p_l134_a802cd0be7_2
        def value_71():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a0e25d4f9ffb.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_4825cc9771(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_71()
            return _Function(unit_a0e25d4f9ffb.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_4825cc9771, invoke, clone, state._function_code(unit_a0e25d4f9ffb.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_4825cc9771), (state, ))
        value_72 = value_71()
        value_73 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_types_ts:974", "isArrayBufferLike", 1.0, "", True, True, value_72, True)
        value_74 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_70, "is", value_73, True)
        value_75 = local_t2p_l134_a802cd0be7_2
        def value_76():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_f182af95c2a4.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_6198b542e6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_76()
            return _Function(unit_f182af95c2a4.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_6198b542e6, invoke, clone, state._function_code(unit_f182af95c2a4.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_6198b542e6), (state, ))
        value_77 = value_76()
        value_78 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_types_ts:1112", "isArrayBufferSource", 1.0, "", True, True, value_77, True)
        value_79 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_75, "isSource", value_78, True)
        value_80 = local_t2p_l134_a802cd0be7_2
        value_81 = local_t2p_l135_096085a258_4
        value_82 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_81, True)
        value_83 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_80, "fromSource", value_82, True)
        value_84 = local_t2p_l134_a802cd0be7_2
        value_85 = local_t2p_l136_ae846fa7aa_9
        value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_85, True)
        value_87 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_84, "toBase64", value_86, True)
        value_88 = local_t2p_l134_a802cd0be7_2
        value_89 = local_t2p_l137_81d478ef98_14
        value_90 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_89, True)
        value_91 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_88, "fromBase64", value_90, True)
        value_92 = local_t2p_l134_a802cd0be7_2
        value_93 = local_t2p_l138_ca7e7b6362_19
        value_94 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_93, True)
        value_95 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_92, "toHex", value_94, True)
        value_96 = local_t2p_l134_a802cd0be7_2
        value_97 = local_t2p_l139_5521bc3a57_24
        value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_97, True)
        value_99 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_96, "fromHex", value_98, True)
        value_100 = local_t2p_l134_a802cd0be7_2
        value_101 = value_100
        value_102 = state.global_vendor_cosmokit_src_types_ts_base64ToArr_d3099c0403
        value_102 = value_102._value if not value_102._state else value_102.get()
        value_103 = state.global_vendor_cosmokit_src_types_ts_Binary_1319_f32c0eee78
        value_103 = value_103._value if not value_103._state else value_103.get()
        value_104 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_103, "Binary", True)
        value_105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_104, "fromBase64", True)
        value_106 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_102, value_105, True)
        value_107 = state.global_vendor_cosmokit_src_types_ts_arrayBuffer_b4ee1204e4
        value_107 = value_107._value if not value_107._state else value_107.get()
        value_108 = state.global_vendor_cosmokit_src_types_ts_Binary_1319_f32c0eee78
        value_108 = value_108._value if not value_108._state else value_108.get()
        value_109 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_108, "Binary", True)
        value_110 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_109, "toBase64", True)
        value_111 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_107, value_110, True)
        value_112 = state.global_vendor_cosmokit_src_types_ts_hexToArrayB_0a8fb61ef6
        value_112 = value_112._value if not value_112._state else value_112.get()
        value_113 = state.global_vendor_cosmokit_src_types_ts_Binary_1319_f32c0eee78
        value_113 = value_113._value if not value_113._state else value_113.get()
        value_114 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_113, "Binary", True)
        value_115 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_114, "fromHex", True)
        value_116 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_112, value_115, True)
        value_117 = state.global_vendor_cosmokit_src_types_ts_arrayBuffer_96d78f8535
        value_117 = value_117._value if not value_117._state else value_117.get()
        value_118 = state.global_vendor_cosmokit_src_types_ts_Binary_1319_f32c0eee78
        value_118 = value_118._value if not value_118._state else value_118.get()
        value_119 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_118, "Binary", True)
        value_120 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_119, "toHex", True)
        value_121 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_117, value_120, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_6440_6b19e2e3c9 = False
def fn_vendor_cosmokit_src_types_ts_t2p_fn_6440_6b19e2e3c9(state, local_t2p_l425_ecf64a3b95_0, local_t2p_l426_7af04a8f4d_1, local_t2p_l427_7597dba74e_2, local_t2p_l428_bb839307d8_3, local_t2p_l429_566fb868c4_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_fn_6440_6b19e2e3c9"
    if not _by_value:
        local_t2p_l428_bb839307d8_3 = local_t2p_l428_bb839307d8_3._value if not local_t2p_l428_bb839307d8_3._state else local_t2p_l428_bb839307d8_3.get()
        local_t2p_l429_566fb868c4_4 = local_t2p_l429_566fb868c4_4._value if not local_t2p_l429_566fb868c4_4._state else local_t2p_l429_566fb868c4_4.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_6440_6b19e2e3c9, unit_3d0c4d3b503e, unit_73e301235121, unit_8bbb157562b1, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_6440_6b19e2e3c9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_6440_6b19e2e3c9 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "viewA", False, True)
        local_t2p_l430_688a88d892_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "viewB", False, True)
        local_t2p_l431_a3c7a6ae7b_8 = value_8
        value_10 = local_t2p_l428_bb839307d8_3
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "byteLength", True)
        value_12 = local_t2p_l429_566fb868c4_4
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "byteLength", True)
        value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_11, value_13, True)
        value_15 = not (value_14)
        value_16 = value_15
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_17, True)
        if value_18:
            value_19 = False
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_19,))
            return value_20
        else:
            pass
        value_21 = local_t2p_l430_688a88d892_6
        value_22 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Uint8Array", True, True)
        value_23 = local_t2p_l428_bb839307d8_3
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l432_a407c87dff_25 = _Cell(value_25)
        value_27 = local_t2p_l432_a407c87dff_25
        value_28 = value_27
        value_29 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_22, value_28, True)
        value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_29, True)
        value_31 = local_t2p_l431_a3c7a6ae7b_8
        value_32 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Uint8Array", True, True)
        value_33 = local_t2p_l429_566fb868c4_4
        value_34 = _Cell(value_33)
        value_35 = _Vector([value_34], 1)
        local_t2p_l433_9754cc4ce1_35 = _Cell(value_35)
        value_37 = local_t2p_l433_9754cc4ce1_35
        value_38 = value_37
        value_39 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_32, value_38, True)
        value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_31, value_39, True)
        value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "i", True, True)
        local_t2p_l434_82ee72bd7a_41 = _Cell(value_41)
        value_43 = local_t2p_l434_82ee72bd7a_41._value if not local_t2p_l434_82ee72bd7a_41._state else local_t2p_l434_82ee72bd7a_41.get()
        value_44 = 0.0
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_44,))
        value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_43, value_45, True)
        value_47 = local_t2p_l434_82ee72bd7a_41._value if not local_t2p_l434_82ee72bd7a_41._state else local_t2p_l434_82ee72bd7a_41.get()
        value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_47, True)
        local_t2p_l434_82ee72bd7a_41._value = value_48
        local_t2p_l434_82ee72bd7a_41._state = 0
        while True:
            value_49 = local_t2p_l434_82ee72bd7a_41._value if not local_t2p_l434_82ee72bd7a_41._state else local_t2p_l434_82ee72bd7a_41.get()
            value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_49, True)
            value_51 = local_t2p_l430_688a88d892_6
            value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_51, True)
            value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_52, "length", True)
            value_54 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_50, value_53, "Lt", True)
            value_55 = value_54
            value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_55,))
            value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_56, True)
            value_58 = value_57
            if not value_58:
                break
            try:
                value_59 = local_t2p_l430_688a88d892_6
                value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_59, True)
                value_61 = local_t2p_l434_82ee72bd7a_41._value if not local_t2p_l434_82ee72bd7a_41._state else local_t2p_l434_82ee72bd7a_41.get()
                value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_61, True)
                value_63 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_60, value_62, True)
                value_64 = local_t2p_l431_a3c7a6ae7b_8
                value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_64, True)
                value_66 = local_t2p_l434_82ee72bd7a_41._value if not local_t2p_l434_82ee72bd7a_41._state else local_t2p_l434_82ee72bd7a_41.get()
                value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_66, True)
                value_68 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_65, value_67, True)
                value_69 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_63, value_68, True)
                value_70 = not (value_69)
                value_71 = value_70
                value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_71,))
                value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_72, True)
                if value_73:
                    value_74 = False
                    value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_74,))
                    return value_75
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_76 = local_t2p_l434_82ee72bd7a_41._value if not local_t2p_l434_82ee72bd7a_41._state else local_t2p_l434_82ee72bd7a_41.get()
                value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_76, True)
                local_t2p_l434_82ee72bd7a_41._value = value_77
                local_t2p_l434_82ee72bd7a_41._state = 0
                value_78 = local_t2p_l434_82ee72bd7a_41._value if not local_t2p_l434_82ee72bd7a_41._state else local_t2p_l434_82ee72bd7a_41.get()
                value_79 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_78, "i", True)
                value_80 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_79, True)
                local_t2p_l435_db9aa165d2_80 = value_80
                value_82 = local_t2p_l435_db9aa165d2_80
                value_83 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_82, 1.0, True)
                local_t2p_l436_f9299e6a57_83 = value_83
                value_85 = local_t2p_l434_82ee72bd7a_41._value if not local_t2p_l434_82ee72bd7a_41._state else local_t2p_l434_82ee72bd7a_41.get()
                value_86 = local_t2p_l436_f9299e6a57_83
                value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_85, value_86, True)
                value_88 = local_t2p_l435_db9aa165d2_80
                value_89 = value_88
            except _Continue:
                continue
            except _Break:
                break
        value_90 = True
        value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_90,))
        return value_91
        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_92
        return None
    except _Return as returned:
        return returned.value
