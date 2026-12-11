import SimpleModal from "@bciers/components/modal/SimpleModal";

type RemovalScope = "report" | "facility";

const SCOPE_TEXT: Record<RemovalScope, string> = {
  report: "this report",
  facility: "this facility's report",
};

interface Props {
  open: boolean;
  activityName?: string;
  scope?: RemovalScope;
  onCancel: () => void;
  onConfirm: () => void;
}

export default function ActivityRemovalModal({
  open,
  activityName,
  scope = "report",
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
      proceed, any data entered for this activity will be removed from{" "}
      {SCOPE_TEXT[scope]}.
    </SimpleModal>
  );
}
