import SimpleModal from "@bciers/components/modal/SimpleModal";

interface Props {
  open: boolean;
  activityName?: string;
  onCancel: () => void;
  onConfirm: () => void;
}

export default function ActivityRemovalModal({
  open,
  activityName,
  onCancel,
  onConfirm,
}: Readonly<Props>) {
  return (
    <SimpleModal
      title="Confirmation"
      open={open}
      onCancel={onCancel}
      onConfirm={onConfirm}
      confirmText="Remove activity"
    >
      Are you sure you want to remove <strong>{activityName}</strong>? If you
      proceed, any data entered for this activity will be removed from this
      report.
    </SimpleModal>
  );
}
