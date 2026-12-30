# Behaviour when a product is deleted (LFO vs SFO)

Unlike activities, regulated products can't be selected or deselected in the Review Facility Information page. Operators must select the regulated products for the whole operation in the **Review Operation Information** page.

## Products in Production Data (LFO vs SFO)

- **LFO**: every product selected in Review Operation Information shows in each facility's Production Data page. They select or deselect the products that apply to each facility.
- **SFO**: every product selected in Review Operation Information shows in the Production Data page. Because an SFO reports for the whole operation, they can't select or deselect products in Production Data.

## Removing a product (LFO vs SFO)

When the operator removes a product in Review Operation Information, they are asked to confirm. Once they confirm, the emissions allocated to that product are deallocated. Then:

- **LFO**: facilities are marked as incomplete so the user has to reallocate the emissions.
- **SFO**: the operator has to reallocate the emissions in the Allocation of Emissions page.
