from registration.enums.enums import RegistrationTableNames
from rls.enums import RlsOperations, RlsRoles
from rls.utils.helpers import (
    generate_policy_mapping,
    generate_rls_grants,
    generate_rls_policies,
)


class Rls:
    enable_rls = True
    schema = "erc"
    table = RegistrationTableNames.OPERATION
    using_statement = """
                    operator_id IN (
        SELECT uo.operator_id
        FROM erc.user_operator uo
        WHERE uo.user_id = current_setting('my.guid', true)::uuid
          AND uo.status = 'Approved'
    )
                    """

    role_grants_mapping = {
        RlsRoles.INDUSTRY_USER: [
            RlsOperations.SELECT,
            RlsOperations.INSERT,
            RlsOperations.UPDATE,
        ],
        # To issue BORO ID and BCGHG ID
        RlsRoles.CAS_DIRECTOR: [RlsOperations.SELECT, RlsOperations.UPDATE],
        RlsRoles.CAS_ADMIN: [RlsOperations.SELECT],
        # CAS_ANALYST needs to be able to update the operator_id field when transferring an operation
        RlsRoles.CAS_ANALYST: [RlsOperations.SELECT, RlsOperations.UPDATE],
        RlsRoles.CAS_VIEW_ONLY: [RlsOperations.SELECT],
    }
    grants = generate_rls_grants(role_grants_mapping, RegistrationTableNames.OPERATION)
    # M2M relationships
    m2m_models_grants_mapping = {
        RegistrationTableNames.OPERATION_CONTACTS: {
            RlsRoles.INDUSTRY_USER: [
                RlsOperations.SELECT,
                RlsOperations.INSERT,
                RlsOperations.UPDATE,
                RlsOperations.DELETE,  # Granting this permission so that user can remove the instance from the through table
            ],
            RlsRoles.CAS_DIRECTOR: [
                RlsOperations.SELECT,
                RlsOperations.DELETE,
            ],  # Granting delete permission so that user can remove the instance from the through table when transferring an operation,
            RlsRoles.CAS_ADMIN: [
                RlsOperations.SELECT,
            ],
            RlsRoles.CAS_ANALYST: [
                RlsOperations.SELECT,
                RlsOperations.DELETE,
            ],  # Granting this permission so that user can remove the instance from the through table when transferring an operation,
            RlsRoles.CAS_VIEW_ONLY: [RlsOperations.SELECT],
        },
        RegistrationTableNames.OPERATION_REGULATED_PRODUCTS: {
            RlsRoles.INDUSTRY_USER: [
                RlsOperations.SELECT,
                RlsOperations.INSERT,
                RlsOperations.UPDATE,
                RlsOperations.DELETE,  # Granting this permission so that user can remove the instance from the through table
            ],
            RlsRoles.CAS_DIRECTOR: [RlsOperations.SELECT],
            RlsRoles.CAS_ADMIN: [RlsOperations.SELECT],
            RlsRoles.CAS_ANALYST: [RlsOperations.SELECT],
            RlsRoles.CAS_VIEW_ONLY: [RlsOperations.SELECT],
        },
        RegistrationTableNames.OPERATION_ACTIVITIES: {
            RlsRoles.INDUSTRY_USER: [
                RlsOperations.SELECT,
                RlsOperations.INSERT,
                RlsOperations.UPDATE,
                RlsOperations.DELETE,  # Granting this permission so that user can remove the instance from the through table
            ],
            RlsRoles.CAS_DIRECTOR: [RlsOperations.SELECT],
            RlsRoles.CAS_ADMIN: [RlsOperations.SELECT],
            RlsRoles.CAS_ANALYST: [RlsOperations.SELECT],
            RlsRoles.CAS_VIEW_ONLY: [RlsOperations.SELECT],
        },
    }
    m2m_rls_list = generate_m2m_rls(m2m_models_grants_mapping)

    industry_user_using_statement = """
        exists (
            select 1 from erc.user_operator uo
            where uo.user_id = current_setting('my.guid', true)::uuid
            and uo.operator_id = operation.operator_id
            and uo.status='Approved'
        )
    """
    # Industry Users must also be able to select an Operation if their approved Operator has ever owned the Operation
    industry_user_select_using_statement = """
            exists (
                select 1 from erc.user_operator uo
                where uo.user_id = current_setting('my.guid', true)::uuid
                and uo.operator_id = operation.operator_id
                and uo.status='Approved'

                union

                select 1 from erc.user_operator uo
                join erc.operation_designated_operator_timeline tl
                on tl.operation_id = operation.id
                and tl.operator_id = uo.operator_id
                and uo.user_id = current_setting('my.guid', true)::uuid
                and uo.status='Approved'

            )
        """

    role_operation_policy_map = {
        RlsRoles.INDUSTRY_USER: [
            {RlsOperations.SELECT.value: industry_user_select_using_statement},
            {RlsOperations.INSERT.value: industry_user_using_statement},
            {RlsOperations.UPDATE.value: industry_user_using_statement},
        ],
        RlsRoles.CAS_DIRECTOR: [{RlsOperations.SELECT.value: "true", RlsOperations.UPDATE.value: "true"}],
        RlsRoles.CAS_ADMIN: [{RlsOperations.SELECT.value: "true"}],
        RlsRoles.CAS_ANALYST: [{RlsOperations.SELECT.value: "true", RlsOperations.UPDATE.value: "true"}],
        RlsRoles.CAS_VIEW_ONLY: [{RlsOperations.SELECT.value: "true"}],
    }

    role_policy_mapping = generate_policy_mapping(
        role_operation_policy_mapping=role_operation_policy_map,
    )

    policies = generate_rls_policies(role_policy_mapping, table)
